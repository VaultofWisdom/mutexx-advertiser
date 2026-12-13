"""
The chat column - an AI that operates the Advertiser the way the user would.

Four brains, one conversation: Claude through the user's own Claude Code login
(the subscription, for their own use), and Claude, ChatGPT or Gemini through the API
keys that Settings -> AI already holds for writing copy. Every brain gets the same
instruction (anweisung.md) and the same tool list (tools.py); a new brain gets no
prompt of its own and no bigger list.

The conversation lives here, in the app process, not in the page: closing the window
loses nothing, and a reload picks up where it was. The page polls state(since) and
draws what changed.

What the brains may not do is decided by what does not exist: there is no tool that
publishes, deletes, spends or hands out a key. Those go through propose_action, and
only the user's click in the column carries them out - see actions.py.
"""

from __future__ import annotations

import json
import os
import sys
import threading
import time
import traceback
import uuid
from typing import Any

from .. import core, i18n

# The order "automatic" tries the keys in, after the Claude Code login.
KEY_ORDER = ("anthropic", "openai", "gemini")
BRAINS = ("claude-code",) + KEY_ORDER
CHOICES = ("auto",) + BRAINS + ("off",)

MAX_ENTRIES = 400
# What the column shows of a tool result. The model gets the whole thing.
SHOW_LIMIT = 6000
# How many earlier exchanges a brain is reminded of when it joins a conversation it
# has no memory of: after a switch, after a restart, after a lost session.
REMINDER_EXCHANGES = 12

INSTRUCTION_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "anweisung.md")


def chat_dir() -> str:
    """Computed on every call: the tests move core.DATA_DIR at run time."""
    path = os.path.join(core.DATA_DIR, "chat")
    os.makedirs(path, exist_ok=True)
    return path


def instruction() -> str:
    with open(INSTRUCTION_PATH, encoding="utf-8") as handle:
        return handle.read()


# ---------------------------------------------------------------------------
# Choosing the brain
# ---------------------------------------------------------------------------

def choose_brain(choice: str, code: dict, keys: dict) -> tuple[str | None, str]:
    """Which brain answers - and if none, the catalogue key that says why.

    `code` is the Claude Code status ({"installed", "logged_in"}), `keys` says which
    providers have a key. "auto" takes the Claude Code login first, then the first
    key in the order Claude, ChatGPT, Gemini.

    A fixed choice never falls back to another brain. Someone who picked ChatGPT and
    silently got Claude has had their product data sent somewhere they did not
    choose - better an honest "no key" than a helpful surprise.
    """
    code_ready = bool(code.get("installed") and code.get("logged_in"))
    if choice == "off":
        return None, "chat.msg.off"
    if choice == "claude-code":
        if code_ready:
            return "claude-code", ""
        return None, "chat.msg.no_login" if code.get("installed") else "chat.msg.no_code"
    if choice in KEY_ORDER:
        return (choice, "") if keys.get(choice) else (None, "chat.msg.no_key")
    # "auto", and anything unknown that an old configuration might still hold.
    if code_ready:
        return "claude-code", ""
    for provider in KEY_ORDER:
        if keys.get(provider):
            return provider, ""
    return None, "chat.msg.no_brain"


def configured_choice(config: dict) -> str:
    choice = str((config.get("chat") or {}).get("brain") or "auto")
    return choice if choice in CHOICES else "auto"


def keys_present(config: dict) -> dict[str, bool]:
    return {provider: bool(core._key(config, provider)) for provider in KEY_ORDER}


def brain_service(brain: str) -> str:
    """How copy written by this brain is labelled (assets.source.chat_<service>)."""
    return {"claude-code": "app_code", "anthropic": "app_anthropic",
            "openai": "app_openai", "gemini": "app_gemini"}.get(brain, "app_desktop")


# ---------------------------------------------------------------------------
# The context line
# ---------------------------------------------------------------------------

def _clean(text: Any, limit: int = 80) -> str:
    """Names in the context line come from the page - product and community names,
    some of them written by strangers. One line, no brackets, short."""
    value = " ".join(str(text or "").split())
    value = value.replace("[", "(").replace("]", ")")
    return value[:limit]


def context_line(language: str, view: str = "", item: str = "", item_id: str = "") -> str:
    """The line in front of every message: which language to answer in, and where the
    user is looking. The same format in every Mutexx product (see _KI/README.md), so
    'this one here' means the same thing everywhere."""
    language_name = {"de": "Deutsch", "en": "Englisch"}.get(i18n.normalise(language), "Englisch")
    line = (f"[Antworte in der Sprache, in der der Nutzer schreibt "
            f"(App-Sprache: {language_name}).")
    where = " › ".join(part for part in (_clean(view), _clean(item)) if part)
    if where:
        line += f" Ansicht: {where}"
        if _clean(item_id, 160):
            line += f" (id {_clean(item_id, 160)})"
    return line + "]"


# ---------------------------------------------------------------------------
# Claude Code status - cached, because `claude auth status` takes a moment
# ---------------------------------------------------------------------------

_code_cache: dict[str, Any] = {"at": 0.0, "status": None, "refreshing": False}
_code_lock = threading.Lock()
CODE_CACHE_SECONDS = 60


def _refresh_code_status() -> dict:
    from . import brain_code
    status = brain_code.status()
    with _code_lock:
        _code_cache.update({"status": status, "at": time.time(), "refreshing": False})
    return status


def code_status(fresh: bool = False, wait: bool = False) -> dict:
    """The Claude Code status, without making a page poll wait on a child process.

    `fresh` asks Claude Code now and waits (Settings -> Check). `wait` waits only if
    nothing is known yet (a turn has to know before it picks a brain). Otherwise a
    stale or missing value is refreshed in the background, and until the first answer
    the status says "checking"."""
    with _code_lock:
        cached = _code_cache["status"]
        stale = not cached or time.time() - _code_cache["at"] > CODE_CACHE_SECONDS
        start_background = stale and not fresh and not (wait and not cached) \
            and not _code_cache["refreshing"]
        if start_background:
            _code_cache["refreshing"] = True
    if fresh or (wait and not cached):
        return dict(_refresh_code_status())
    if start_background:
        threading.Thread(target=_refresh_code_status, daemon=True).start()
    return dict(cached) if cached else {"installed": False, "logged_in": False,
                                        "subscription": "", "checking": True}


_token: dict[str, str] = {}


def tool_token() -> str:
    """The secret the MCP bridge shows the app. New on every start, kept in the
    endpoint file inside the user's data folder only."""
    if not _token:
        import secrets
        _token["value"] = secrets.token_urlsafe(24)
    return _token["value"]


def write_endpoint(port: int) -> None:
    path = os.path.join(chat_dir(), "endpoint.json")
    with open(path, "w", encoding="utf-8") as handle:
        json.dump({"port": port, "token": tool_token(), "pid": os.getpid()}, handle)


def brains_overview(config: dict, fresh: bool = False) -> dict:
    """Everything Settings -> AI and the chat header need, without a single secret."""
    code = code_status(fresh)
    keys = keys_present(config)
    choice = configured_choice(config)
    active, reason = choose_brain(choice, code, keys)
    return {
        "choice": choice,
        "active": active or "",
        "reason": reason,
        "code": {"installed": code.get("installed", False),
                 "logged_in": code.get("logged_in", False),
                 "subscription": code.get("subscription", ""),
                 "checking": bool(code.get("checking"))},
        "keys": keys,
        "models": {provider: str((config.get(provider) or {}).get("model") or "")
                   for provider in KEY_ORDER},
        # The entry for Claude Desktop's mcpServers - paths only, no secret.
        "mcp": {"command": sys.executable,
                "args": [os.path.join(core.APP_DIR, "start.py"), "--mcp"],
                "env": {"MUTEXX_ADVERTISER_HOME": core.HOME_DIR}},
    }


# ---------------------------------------------------------------------------
# Errors a brain reports - catalogue keys, like every other message in the app
# ---------------------------------------------------------------------------

class BrainError(Exception):
    def __init__(self, key: str, **params: Any) -> None:
        super().__init__(key)
        self.key = key
        self.params = params


# ---------------------------------------------------------------------------
# One turn: what a brain reports back while it works
# ---------------------------------------------------------------------------

class Turn:
    """The handle a brain works through. It never touches the entry list itself."""

    def __init__(self, conversation: "Conversation", brain: str) -> None:
        self.conversation = conversation
        self.brain = brain
        self.service = brain_service(brain)

    @property
    def cancelled(self) -> bool:
        return self.conversation.cancel.is_set()

    def live(self, delta: str) -> None:
        self.conversation._live(delta)

    def text(self, text: str) -> None:
        if text and text.strip():
            self.conversation._add({"kind": "ai", "text": text.strip(), "brain": self.brain})
        self.conversation._live_clear()

    def step(self, call_id: str, name: str, arguments: Any) -> None:
        self.conversation._step(call_id, name, arguments)

    def result(self, call_id: str, output: str, error: bool = False) -> None:
        self.conversation._result(call_id, output, error)

    def note(self, key: str, level: str = "warn", **params: Any) -> None:
        self.conversation._add({"kind": "note", "level": level,
                                "msg": i18n.message(key, **params)})

    def pull(self) -> list[str]:
        """Interjections that arrived while the brain was working - for the brains
        that read them between two rounds (API and REST)."""
        return self.conversation._pull()

    def run_tool(self, call_id: str, name: str, arguments: dict) -> tuple[str, bool]:
        """Runs a tool in this process and records the step. Errors go back to the
        model as a result rather than ending the turn - it can usually recover."""
        from . import tools
        self.step(call_id, name, arguments)
        try:
            output = tools.call(name, arguments, service=self.service)
            error = False
        except tools.ToolError as problem:
            output, error = str(problem), True
        except Exception as problem:  # noqa: BLE001 - a broken tool is not a broken chat
            traceback.print_exc()
            output, error = f"{type(problem).__name__}: {problem}", True
        self.result(call_id, output, error)
        return output, error


# ---------------------------------------------------------------------------
# The conversation
# ---------------------------------------------------------------------------

class Conversation:
    """One conversation per app. The page draws it, the brains append to it."""

    def __init__(self, path: str | None = None) -> None:
        self.path = path or os.path.join(chat_dir(), "chat.json")
        self.lock = threading.RLock()
        self.entries: list[dict] = []
        self.rev = 0
        self.seq = 0
        self.epoch = uuid.uuid4().hex[:12]
        self.working = False
        self.started_at = 0.0
        self.finished_at = 0.0
        self.brain = ""
        self.live = ""
        # Messages not yet handed to a brain: (entry id, text with context line).
        self.pending: list[tuple[int, str]] = []
        self.cancel = threading.Event()
        self.thread: threading.Thread | None = None
        self.runner: Any = None
        # Memory: which brain remembers this conversation, and what it needs for it.
        # Claude Code keeps a session id (survives a restart), the API brains keep
        # their message list in memory (does not).
        self.memory_brain = ""
        self.session = ""
        self.histories: dict[str, list] = {}
        # A "show this" request for the page, numbered so it is applied once.
        self.show: dict | None = None
        # What happened in the app that the brain should hear with the next message:
        # the user confirmed or declined a proposal.
        self.notices: list[str] = []
        self._load()

    # -- persistence ---------------------------------------------------------
    def _load(self) -> None:
        try:
            with open(self.path, encoding="utf-8") as handle:
                stored = json.load(handle)
        except (OSError, ValueError):
            return
        if not isinstance(stored, dict):
            return
        self.entries = [entry for entry in stored.get("entries") or [] if isinstance(entry, dict)]
        self.seq = int(stored.get("seq") or len(self.entries))
        self.rev = int(stored.get("rev") or self.seq)
        self.epoch = str(stored.get("epoch") or self.epoch)
        self.session = str(stored.get("session") or "")
        self.memory_brain = "claude-code" if self.session else ""
        # A turn that was running when the app closed is over now.
        for entry in self.entries:
            if entry.get("kind") == "step" and not entry.get("done"):
                entry["done"] = True
                entry["error"] = True
                entry["result"] = ""

    def _save(self) -> None:
        payload = {"version": 1, "epoch": self.epoch, "seq": self.seq, "rev": self.rev,
                   "session": self.session, "entries": self.entries[-MAX_ENTRIES:]}
        temporary = self.path + ".tmp"
        try:
            os.makedirs(os.path.dirname(self.path), exist_ok=True)
            with open(temporary, "w", encoding="utf-8") as handle:
                json.dump(payload, handle, ensure_ascii=False)
            os.replace(temporary, self.path)
        except OSError:
            traceback.print_exc()

    # -- entries -------------------------------------------------------------
    def _bump(self, entry: dict | None = None) -> None:
        self.rev += 1
        if entry is not None:
            entry["rev"] = self.rev

    def _add(self, entry: dict) -> dict:
        with self.lock:
            self.seq += 1
            entry = {"id": self.seq, "time": int(time.time()), **entry}
            self._bump(entry)
            self.entries.append(entry)
            if len(self.entries) > MAX_ENTRIES:
                self.entries = self.entries[-MAX_ENTRIES:]
            self._save()
            return entry

    def _find(self, predicate) -> dict | None:
        for entry in reversed(self.entries):
            if predicate(entry):
                return entry
        return None

    def _live(self, delta: str) -> None:
        with self.lock:
            self.live += delta
            self._bump()

    def _live_clear(self) -> None:
        with self.lock:
            if self.live:
                self.live = ""
                self._bump()

    def _step(self, call_id: str, name: str, arguments: Any) -> None:
        with self.lock:
            self._live_clear()
            self._add({"kind": "step", "call": str(call_id), "tool": name,
                       "args": _summarise_args(arguments), "done": False,
                       "error": False, "result": ""})

    def _result(self, call_id: str, output: str, error: bool) -> None:
        with self.lock:
            entry = self._find(lambda item: item.get("kind") == "step"
                               and item.get("call") == str(call_id))
            if entry is None:
                return
            text = str(output or "")
            entry["result"] = text[:SHOW_LIMIT] + ("…" if len(text) > SHOW_LIMIT else "")
            entry["error"] = bool(error)
            entry["done"] = True
            self._bump(entry)
            self._save()

    def _pull(self) -> list[str]:
        with self.lock:
            taken, self.pending = self.pending, []
            return [message for _entry_id, message in taken]

    # -- the page's side -----------------------------------------------------
    def state(self, since: int = 0, epoch: str = "") -> dict:
        with self.lock:
            fresh = epoch != self.epoch or since > self.rev
            entries = self.entries if fresh else [e for e in self.entries
                                                  if int(e.get("rev") or 0) > since]
            return {
                "epoch": self.epoch,
                "rev": self.rev,
                "reset": fresh,
                "entries": json.loads(json.dumps(entries)),
                "working": self.working,
                "started_at": self.started_at,
                "finished_at": self.finished_at,
                "brain": self.brain,
                "live": self.live,
                "pending": len(self.pending),
                "show": self.show,
            }

    def send(self, text: str, context: dict | None = None) -> dict:
        """A message from the user. While a turn runs it becomes an interjection:
        Claude Code takes it straight away, the other brains between two rounds."""
        text = str(text or "").strip()
        if not text:
            raise BrainError("chat.msg.empty")
        config = core.load_config()
        context = context or {}
        line = context_line(config.get("ui_language", "en"), context.get("view", ""),
                            context.get("item", ""), context.get("id", ""))
        with self.lock:
            message = "\n".join(self.notices + [line, text])
            self.notices = []
            entry = self._add({"kind": "you", "text": text})
            if self.working:
                runner = self.runner
                if runner is not None and getattr(runner, "interject", None) and runner.interject(message):
                    return {"ok": True, "queued": False}
                self.pending.append((entry["id"], message))
                self._bump()
                return {"ok": True, "queued": True}
            self.pending.append((entry["id"], message))
            self.working = True
            self.started_at = time.time()
            self.cancel.clear()
            self._bump()
            self.thread = threading.Thread(target=self._work, daemon=True)
            self.thread.start()
        return {"ok": True, "queued": False}

    def stop(self) -> None:
        with self.lock:
            if not self.working:
                return
            self.cancel.set()
            runner = self.runner
        if runner is not None and getattr(runner, "stop", None):
            try:
                runner.stop()
            except Exception:  # noqa: BLE001
                traceback.print_exc()

    def new(self) -> None:
        """Starts over: the column empties, and no brain remembers the old one."""
        self.stop()
        thread = self.thread
        if thread is not None and thread is not threading.current_thread():
            thread.join(timeout=5)
        with self.lock:
            self.entries = []
            self.pending = []
            self.live = ""
            self.session = ""
            self.memory_brain = ""
            self.histories = {}
            self.show = None
            self.notices = []
            self.epoch = uuid.uuid4().hex[:12]
            self._bump()
            self._save()

    def note_for_brain(self, text: str) -> None:
        """Tells the brain what the user did with a proposal: straight away if it is
        working, otherwise with the next message. Never starts a turn on its own."""
        notice = f"[{text}]"
        with self.lock:
            if self.working:
                runner = self.runner
                if runner is not None and getattr(runner, "interject", None) and runner.interject(notice):
                    return
                self.pending.append((self.seq + 1, notice))
                return
            self.notices.append(notice)

    def request_show(self, view: str, item_id: str = "") -> dict:
        with self.lock:
            number = (self.show or {}).get("seq", 0) + 1
            self.show = {"seq": number, "view": view, "id": item_id}
            self._bump()
            return dict(self.show)

    def add_action(self, entry: dict) -> dict:
        return self._add({"kind": "action", **entry})

    def find_action(self, action_id: str) -> dict | None:
        with self.lock:
            return self._find(lambda item: item.get("kind") == "action"
                              and item.get("action_id") == action_id)

    def update_action(self, entry: dict, **changes: Any) -> None:
        with self.lock:
            entry.update(changes)
            self._bump(entry)
            self._save()

    # -- the brain's side ----------------------------------------------------
    def _reminder(self, upto: int) -> str:
        """The last exchanges before entry `upto`, for a brain that does not
        remember them."""
        lines: list[str] = []
        for entry in self.entries:
            if entry.get("id", 0) >= upto:
                break
            if entry.get("kind") == "you":
                lines.append(f"Nutzer: {entry.get('text', '')}")
            elif entry.get("kind") == "ai":
                lines.append(f"Du: {entry.get('text', '')}")
        lines = lines[-REMINDER_EXCHANGES * 2:]
        if not lines:
            return ""
        return ("[Bisheriger Verlauf dieses Gesprächs, zur Erinnerung - du hast ihn nicht "
                "im Gedächtnis:]\n" + "\n".join(lines) + "\n[Ende des Verlaufs]\n\n")

    def _finish_locked(self) -> None:
        """The turn is over. Called with the lock held, in the same step as the look at
        `pending`: a message that arrives a moment later then finds `working` False and
        starts a turn of its own instead of waiting in `pending` for nobody."""
        self.working = False
        self.live = ""
        self.runner = None
        self.finished_at = time.time()
        self._bump()
        self._save()

    def _work(self) -> None:
        from . import brain_api, brain_code, brain_rest
        finished = False
        try:
            while True:
                with self.lock:
                    # A stop ends the turn it hit; anything written after it is new.
                    self.cancel.clear()
                    if not self.pending:
                        self._finish_locked()
                        finished = True
                        return
                    messages = self.pending
                    self.pending = []
                config = core.load_config()
                brain, reason = choose_brain(configured_choice(config), code_status(wait=True),
                                             keys_present(config))
                turn = Turn(self, brain or "")
                if not brain:
                    turn.note(reason, "warn")
                    continue
                with self.lock:
                    self.brain = brain
                    remembers = self.memory_brain == brain and (
                        bool(self.session) if brain == "claude-code" else bool(self.histories.get(brain)))
                    if not remembers:
                        # A brain that joins now starts from the reminder; whatever
                        # another brain remembered is let go.
                        self.session = ""
                        self.histories = {}
                        self.memory_brain = brain
                    reminder = "" if remembers else self._reminder(messages[0][0])
                prompt = reminder + "\n\n".join(message for _entry_id, message in messages)
                runner = {"claude-code": brain_code.CodeBrain,
                          "anthropic": brain_api.ApiBrain,
                          "openai": brain_rest.OpenAIBrain,
                          "gemini": brain_rest.GeminiBrain}[brain](self, config)
                with self.lock:
                    self.runner = runner
                try:
                    try:
                        runner.run(turn, prompt)
                    except brain_code.SessionLost:
                        # Claude Code forgot the session (cleared, other machine):
                        # once more without it, reminded of what was said.
                        with self.lock:
                            self.session = ""
                            reminder = self._reminder(messages[0][0])
                        runner.run(turn, reminder + "\n\n".join(m for _i, m in messages))
                except BrainError as problem:
                    turn.note(problem.key, "error", **problem.params)
                except Exception as problem:  # noqa: BLE001
                    traceback.print_exc()
                    turn.note("chat.msg.failed", "error", error=f"{type(problem).__name__}: {problem}")
                finally:
                    with self.lock:
                        self.runner = None
                    turn.text(self.live)  # whatever was still streaming
                if self.cancel.is_set():
                    turn.note("chat.msg.stopped", "info")
                    with self.lock:
                        self.pending = []   # interjections for the stopped turn
        finally:
            if not finished:  # an error outside the brain - never leave "working" on
                with self.lock:
                    self._finish_locked()


def _summarise_args(arguments: Any) -> str:
    """One readable line for the step header: the arguments, short."""
    if not arguments:
        return ""
    if isinstance(arguments, str):
        try:
            arguments = json.loads(arguments)
        except ValueError:
            return arguments[:160]
    if not isinstance(arguments, dict):
        return str(arguments)[:160]
    parts = []
    for key, value in arguments.items():
        if isinstance(value, (dict, list)):
            shown = json.dumps(value, ensure_ascii=False)
        else:
            shown = str(value)
        shown = " ".join(shown.split())
        parts.append(f"{key}: {shown[:60]}{'…' if len(shown) > 60 else ''}")
    return ", ".join(parts)[:220]


# ---------------------------------------------------------------------------
# The one conversation of this app
# ---------------------------------------------------------------------------

_conversation: Conversation | None = None
_conversation_lock = threading.Lock()


def conversation() -> Conversation:
    global _conversation
    with _conversation_lock:
        if _conversation is None or not _conversation.path.startswith(core.DATA_DIR):
            _conversation = Conversation()
        return _conversation
