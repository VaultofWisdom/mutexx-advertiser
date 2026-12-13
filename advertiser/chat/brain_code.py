"""
Claude through the user's own Claude Code login - the subscription, for their own use.

The app starts `claude -p` as a child process and talks to it in stream-json both
ways. It reads no token and signs nobody in: whether Claude Code is logged in is
Claude Code's business, and "Sign in" opens Claude Code's own login in a console
window. Anthropic does not allow third-party products to spend someone's claude.ai
subscription on their behalf for other people; run by the owner of the login on
their own machine, for their own campaigns, it is Claude Code doing what it does.

What the child sees is cut down to this app:
  * the instruction comes from anweisung.md (--system-prompt-file), no CLAUDE.md,
    no memory, no git notes, no attachments (CLAUDE_CODE_DISABLE_*);
  * no built-in tools at all (--tools ""), only this app's MCP server
    (--mcp-config + --strict-mcp-config, --allowedTools mcp__mutexx-advertiser);
  * no slash commands, no user settings (--setting-sources project in an empty
    working folder), no inherited CLAUDE*/ANTHROPIC* variables - an API key in the
    environment would quietly turn the subscription into a bill.

The real claude.exe, never claude.cmd: cmd cuts arguments at a line break and
taskkill /T would stop only the wrapper.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import threading
from typing import Any

from .. import core
from . import INSTRUCTION_PATH, BrainError, chat_dir

SERVER_NAME = "mutexx-advertiser"
TOOL_PREFIX = f"mcp__{SERVER_NAME}__"
_NO_WINDOW = 0x08000000 if os.name == "nt" else 0
_NEW_CONSOLE = 0x00000010 if os.name == "nt" else 0

# Kept even though it starts with CLAUDE: someone who moved their Claude Code
# configuration expects the app to find the same login.
_KEEP = {"CLAUDE_CONFIG_DIR"}

_LIMIT_SIGNS = ("usage limit", "rate limit", "limit reached", "limit will reset",
                "5-hour limit", "weekly limit", "out of extra usage")
_LOGIN_SIGNS = ("not logged in", "please run /login", "invalid api key", "authentication",
                "oauth token", "login required")


class SessionLost(Exception):
    """Claude Code no longer knows the session to resume - start fresh, reminded."""


def find_exe() -> str:
    override = os.environ.get("CLAUDE_EXE", "").strip()
    if override and os.path.isfile(override):
        return override
    home = os.path.expanduser("~")
    if os.name == "nt":
        candidates = [shutil.which("claude.exe") or ""]
        appdata = os.environ.get("APPDATA", "")
        if appdata:
            candidates.append(os.path.join(appdata, "npm", "node_modules", "@anthropic-ai",
                                           "claude-code", "bin", "claude.exe"))
        candidates.append(os.path.join(home, ".local", "bin", "claude.exe"))
    else:
        candidates = [shutil.which("claude") or "", os.path.join(home, ".local", "bin", "claude")]
    for candidate in candidates:
        if candidate and os.path.isfile(candidate):
            return candidate
    return ""


def child_env() -> dict[str, str]:
    env = {name: value for name, value in os.environ.items()
           if name in _KEEP or not name.upper().startswith(("CLAUDE", "ANTHROPIC"))}
    env.update({
        "CLAUDE_CODE_DISABLE_CLAUDE_MDS": "1",
        "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1",
        "CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS": "1",
        "CLAUDE_CODE_DISABLE_ATTACHMENTS": "1",
    })
    return env


def status() -> dict:
    """Installed? Logged in? Read from `claude auth status`, the one place that knows.
    Nothing else of its answer is kept - not the address, not the organisation."""
    exe = find_exe()
    if not exe:
        return {"installed": False, "logged_in": False, "subscription": ""}
    try:
        done = subprocess.run([exe, "auth", "status"], capture_output=True, timeout=25,
                              env=child_env(), creationflags=_NO_WINDOW,
                              stdin=subprocess.DEVNULL)
        text = done.stdout.decode("utf-8", "replace")
        data = json.loads(text[text.index("{"):]) if "{" in text else {}
    except (OSError, subprocess.SubprocessError, ValueError):
        return {"installed": True, "logged_in": False, "subscription": ""}
    return {"installed": True, "logged_in": bool(data.get("loggedIn")),
            "subscription": str(data.get("subscriptionType") or data.get("authMethod") or "")}


def open_login() -> bool:
    """Opens Claude Code's own login in a console window. The user signs in there,
    with Anthropic; the app only notices afterwards that it worked."""
    exe = find_exe()
    if not exe or os.name != "nt":
        return False
    subprocess.Popen([exe, "auth", "login"], creationflags=_NEW_CONSOLE, env=child_env())  # noqa: S603
    return True


def mcp_config() -> str:
    """The MCP configuration for the child: this app's own server, started from the
    same Python and the same start.py, pointed at the same data folder."""
    path = os.path.join(chat_dir(), "mcp.json")
    config = {"mcpServers": {SERVER_NAME: {
        "type": "stdio",
        "command": sys.executable,
        "args": [os.path.join(core.APP_DIR, "start.py"), "--mcp"],
        "env": {"MUTEXX_ADVERTISER_HOME": core.HOME_DIR},
    }}}
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(config, handle, indent=1)
    return path


def short_name(name: str) -> str:
    return name[len(TOOL_PREFIX):] if name.startswith(TOOL_PREFIX) else name


def _text_of(content: Any) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(str(part.get("text", "")) for part in content
                         if isinstance(part, dict) and part.get("type") == "text")
    return ""


class CodeBrain:
    def __init__(self, conversation: Any, config: dict) -> None:
        self.conversation = conversation
        self.config = config
        self.process: subprocess.Popen | None = None
        self.lock = threading.Lock()
        self.stdin_open = False
        self.in_flight = 0
        self.stderr_tail = ""

    # -- the conversation's side -----------------------------------------------
    def interject(self, message: str) -> bool:
        """Hands an interjection to the running process. False if it can no longer
        take one - the conversation then keeps it for the next turn."""
        with self.lock:
            if not (self.process and self.stdin_open):
                return False
            try:
                self._write(message)
            except OSError:
                return False
            return True

    def stop(self) -> None:
        process = self.process
        if not process or process.poll() is not None:
            return
        if os.name == "nt":
            subprocess.run(["taskkill", "/PID", str(process.pid), "/T", "/F"],  # noqa: S607
                           capture_output=True, creationflags=_NO_WINDOW)
        else:
            process.kill()

    # -- one turn ----------------------------------------------------------------
    def _write(self, message: str) -> None:
        line = json.dumps({"type": "user", "message": {
            "role": "user", "content": [{"type": "text", "text": message}]}}, ensure_ascii=False)
        assert self.process and self.process.stdin
        self.process.stdin.write((line + "\n").encode("utf-8"))
        self.process.stdin.flush()
        self.in_flight += 1

    def _close_stdin(self) -> None:
        if self.stdin_open and self.process and self.process.stdin:
            try:
                self.process.stdin.close()
            except OSError:
                pass
        self.stdin_open = False

    def _command(self, exe: str) -> list[str]:
        command = [exe, "-p",
                   "--input-format", "stream-json", "--output-format", "stream-json",
                   "--verbose", "--include-partial-messages", "--replay-user-messages",
                   "--system-prompt-file", INSTRUCTION_PATH,
                   "--mcp-config", mcp_config(), "--strict-mcp-config",
                   "--tools", "", "--allowedTools", f"mcp__{SERVER_NAME}",
                   "--disable-slash-commands", "--setting-sources", "project"]
        if self.conversation.session:
            command += ["--resume", self.conversation.session]
        return command

    def _drain_stderr(self) -> None:
        assert self.process and self.process.stderr
        for raw in self.process.stderr:
            self.stderr_tail = (self.stderr_tail + raw.decode("utf-8", "replace"))[-4000:]

    def run(self, turn: Any, prompt: str) -> None:
        exe = find_exe()
        if not exe:
            raise BrainError("chat.msg.no_code")
        resuming = bool(self.conversation.session)
        self.process = subprocess.Popen(  # noqa: S603 - our own command line
            self._command(exe), stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, cwd=chat_dir(), env=child_env(), creationflags=_NO_WINDOW)
        threading.Thread(target=self._drain_stderr, daemon=True).start()
        with self.lock:
            self.stdin_open = True
            self._write(prompt)

        finished = False
        problem: BrainError | None = None
        seen: set[tuple[str, int, str]] = set()
        try:
            assert self.process.stdout
            for raw in self.process.stdout:
                try:
                    event = json.loads(raw.decode("utf-8", "replace"))
                except ValueError:
                    continue
                kind = event.get("type")
                if kind == "system" and event.get("subtype") == "init":
                    self._on_init(turn, event)
                elif kind == "stream_event":
                    inner = event.get("event") or {}
                    delta = inner.get("delta") or {}
                    if inner.get("type") == "content_block_delta" and delta.get("type") == "text_delta":
                        turn.live(delta.get("text", ""))
                elif kind == "assistant":
                    self._on_assistant(turn, event, seen)
                elif kind == "user":
                    self._on_user(turn, event)
                elif kind == "result":
                    finished = True
                    if event.get("is_error") or str(event.get("subtype", "")).startswith("error"):
                        problem = self._classify(str(event.get("result") or ""), resuming)
                    with self.lock:
                        # Close only when nothing written is still unanswered: an
                        # interjection that arrived during this turn gets its own.
                        if self.in_flight <= 0 or problem is not None:
                            self._close_stdin()
                if turn.cancelled:
                    break
        finally:
            with self.lock:
                self._close_stdin()
            try:
                self.process.wait(timeout=15)
            except subprocess.TimeoutExpired:
                self.stop()
        if turn.cancelled:
            return
        if problem is not None:
            raise problem
        if not finished:
            raise self._classify(self.stderr_tail, resuming, fallback=True)

    def _on_assistant(self, turn: Any, event: dict, seen: set) -> None:
        message = event.get("message") or {}
        for index, block in enumerate(message.get("content") or []):
            # With partial messages on, a block can come round twice.
            marker = (str(message.get("id")), index, json.dumps(block, sort_keys=True)[:200])
            if marker in seen:
                continue
            seen.add(marker)
            if block.get("type") == "text":
                turn.text(block.get("text", ""))
            elif block.get("type") == "tool_use":
                turn.step(block.get("id", ""), short_name(block.get("name", "")),
                          block.get("input") or {})

    def _on_user(self, turn: Any, event: dict) -> None:
        if event.get("isReplay"):
            # Claude Code took up one of the messages written to it.
            with self.lock:
                self.in_flight = max(0, self.in_flight - 1)
        for block in (event.get("message") or {}).get("content") or []:
            if isinstance(block, dict) and block.get("type") == "tool_result":
                turn.result(block.get("tool_use_id", ""), _text_of(block.get("content")),
                            bool(block.get("is_error")))

    def _on_init(self, turn: Any, event: dict) -> None:
        session = str(event.get("session_id") or "")
        if session:
            with self.conversation.lock:
                self.conversation.session = session
                self.conversation._save()
        servers = event.get("mcp_servers") or []
        ours = [server for server in servers if server.get("name") == SERVER_NAME]
        if ours and ours[0].get("status") not in ("connected", "pending"):
            turn.note("chat.msg.tools_unreachable", "warn")

    def _classify(self, text: str, resuming: bool, fallback: bool = False) -> BrainError:
        lowered = text.lower()
        if resuming and "no conversation found" in lowered:
            raise SessionLost()
        if any(sign in lowered for sign in _LIMIT_SIGNS):
            return BrainError("chat.msg.limit")
        if any(sign in lowered for sign in _LOGIN_SIGNS):
            return BrainError("chat.msg.no_login")
        detail = " ".join(text.split())[-300:] or "?"
        return BrainError("chat.msg.code_failed" if fallback else "chat.msg.failed", error=detail)
