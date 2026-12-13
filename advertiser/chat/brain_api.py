"""
Claude through the Anthropic API key from Settings -> AI.

The Messages API with tools, streamed, in a loop: Claude answers, asks for tools, gets
every result of one round in one message back, and goes on until it stops asking.
Raw HTTP on the standard library like the rest of the app (core._ask_anthropic) -
the promise is that the Advertiser runs without installing anything.

Three rules from the API that are easy to break and expensive to get wrong:
  * The assistant's content goes back exactly as it came - thinking blocks with
    their signatures included. Rebuilt from the stream below, block by block.
  * After a server-side fallback the blocks before the last `fallback` marker that
    are not text stay out (thinking and tool calls of the declined attempt); the
    marker itself stays where it was.
  * Tool definitions stay the same for the whole conversation, so the prompt cache
    holds; the cache marker sits at the top of the request.
"""

from __future__ import annotations

import json
from typing import Any

from .. import core
from . import BrainError, instruction, net, tools

API_URL = "https://api.anthropic.com/v1/messages"
MAX_ROUNDS = 40
MAX_TOKENS = 32000
# Models that think adaptively and take an effort setting. Anything else (an older
# model typed into Settings) gets the plain request - sending these to a model that
# does not know them turns every call into a 400.
_ADAPTIVE = ("claude-opus-5", "claude-sonnet-5", "claude-fable-5", "claude-mythos-5",
             "claude-haiku-5", "claude-opus-4-6", "claude-opus-4-7", "claude-opus-4-8",
             "claude-sonnet-4-6")
# A tool result longer than this is cut before it goes to the model - one page of a
# forum with 200 communities is not worth a context window.
RESULT_LIMIT = 60000


class Cancelled(Exception):
    pass


def adaptive(model: str) -> bool:
    return model.startswith(_ADAPTIVE)


def echo_safe(content: list[dict]) -> list[dict]:
    """The content as it may go back after a server-side fallback: before the last
    `fallback` block only text survives; the block and everything after it stay."""
    last = max((index for index, block in enumerate(content) if block.get("type") == "fallback"),
               default=-1)
    if last < 0:
        return content
    return [block for index, block in enumerate(content)
            if index >= last or block.get("type") == "text"]


def payload(model: str, history: list[dict]) -> dict:
    body: dict[str, Any] = {
        "model": model,
        "max_tokens": MAX_TOKENS,
        "stream": True,
        "system": instruction(),
        "tools": tools.anthropic_tools(),
        "messages": history,
        # Automatic caching: the request prefix (tools, instruction, conversation so
        # far) is read from cache on the next round instead of paid again.
        "cache_control": {"type": "ephemeral"},
    }
    if adaptive(model):
        body["thinking"] = {"type": "adaptive"}
        body["output_config"] = {"effort": "medium"}
    if model in core._FALLBACK_MODELS:
        body["fallbacks"] = "default"
    return body


def headers(key: str, model: str) -> dict[str, str]:
    result = {"x-api-key": key, "anthropic-version": "2023-06-01", "Accept": "text/event-stream"}
    if model in core._FALLBACK_MODELS:
        result["anthropic-beta"] = "server-side-fallback-2026-07-01"
    return result


def read_stream(lines, turn: Any) -> dict:
    """Rebuilds the message from the event stream. Text goes to the column word by
    word and is committed when its block ends; everything else is collected."""
    message: dict[str, Any] = {"content": [], "stop_reason": None}
    blocks: dict[int, dict] = {}
    for raw in lines:
        if turn.cancelled:
            raise Cancelled()
        line = raw.decode("utf-8", "replace").rstrip("\r\n") if isinstance(raw, bytes) else raw.rstrip("\r\n")
        if not line.startswith("data:"):
            continue
        try:
            data = json.loads(line[5:].strip())
        except ValueError:
            continue
        kind = data.get("type")
        if kind == "message_start":
            message.update({key: value for key, value in (data.get("message") or {}).items()
                            if key != "content"})
        elif kind == "content_block_start":
            block = dict(data.get("content_block") or {})
            if block.get("type") == "tool_use":
                block["_json"] = ""
            blocks[int(data.get("index", len(blocks)))] = block
        elif kind == "content_block_delta":
            block = blocks.get(int(data.get("index", -1)))
            if block is not None:
                _apply(block, data.get("delta") or {}, turn)
        elif kind == "content_block_stop":
            block = blocks.get(int(data.get("index", -1)))
            if block is not None:
                _finish(block, turn)
        elif kind == "message_delta":
            delta = data.get("delta") or {}
            if "stop_reason" in delta:
                message["stop_reason"] = delta.get("stop_reason")
        elif kind == "error":
            error = data.get("error") or {}
            if error.get("type") == "overloaded_error":
                raise BrainError("chat.msg.overloaded", provider=net.PROVIDER_NAMES["anthropic"])
            raise BrainError("chat.msg.api_status", provider=net.PROVIDER_NAMES["anthropic"],
                             status=error.get("type", "error"),
                             detail=str(error.get("message", ""))[:240])
        elif kind == "message_stop":
            break
    message["content"] = [blocks[index] for index in sorted(blocks)]
    for block in message["content"]:
        block.pop("_json", None)
    return message


def _apply(block: dict, delta: dict, turn: Any) -> None:
    kind = delta.get("type")
    if kind == "text_delta":
        block["text"] = block.get("text", "") + delta.get("text", "")
        turn.live(delta.get("text", ""))
    elif kind == "thinking_delta":
        block["thinking"] = block.get("thinking", "") + delta.get("thinking", "")
    elif kind == "signature_delta":
        block["signature"] = block.get("signature", "") + delta.get("signature", "")
    elif kind == "input_json_delta":
        block["_json"] = block.get("_json", "") + delta.get("partial_json", "")
    elif kind == "citations_delta":
        block.setdefault("citations", []).append(delta.get("citation"))


def _finish(block: dict, turn: Any) -> None:
    if block.get("type") == "tool_use":
        raw = block.get("_json", "")
        try:
            block["input"] = json.loads(raw) if raw.strip() else {}
        except ValueError:
            block["input"] = {}
            block["_broken"] = True
    elif block.get("type") == "text":
        turn.text(block.get("text", ""))


class ApiBrain:
    provider = "anthropic"

    def __init__(self, conversation: Any, config: dict) -> None:
        self.conversation = conversation
        self.key = core._key(config, "anthropic")
        self.model = str((config.get("anthropic") or {}).get("model") or "").strip() or core.DEFAULT_MODEL
        self.user_agent = config.get("user_agent", "MutexxAdvertiser")
        self.response = None

    def stop(self) -> None:
        response = self.response
        if response is not None:
            try:
                response.close()
            except Exception:  # noqa: BLE001 - closing is all that is wanted
                pass

    def run(self, turn: Any, prompt: str) -> None:
        if not self.key:
            raise BrainError("chat.msg.no_key")
        history = self.conversation.histories.setdefault(self.provider, [])
        mark = len(history)
        history.append({"role": "user", "content": [{"type": "text", "text": prompt}]})
        try:
            self._loop(turn, history)
        except Cancelled:
            # A half-finished round (tool calls without results) would break the
            # next request. The turn is forgotten; the app keeps what it did.
            del history[mark:]
        except BaseException:
            del history[mark:]
            raise

    def _round(self, turn: Any, history: list[dict]) -> dict:
        self.response = net.open_request(self.provider, API_URL, headers(self.key, self.model),
                                         payload(self.model, history),
                                         user_agent=self.user_agent, model=self.model)
        try:
            return read_stream(self.response, turn)
        except (OSError, ValueError, AttributeError) as error:
            if turn.cancelled:
                raise Cancelled() from None
            raise net.failure(self.provider, 0, str(error), self.model) from None
        finally:
            self.response.close()
            self.response = None

    def _loop(self, turn: Any, history: list[dict]) -> None:
        for _round in range(MAX_ROUNDS):
            message = self._round(turn, history)
            stop = message.get("stop_reason")
            if stop == "refusal":
                raise BrainError("chat.msg.refused")
            content = echo_safe(message.get("content") or [])
            if stop == "max_tokens":
                # A tool call cut off in the middle cannot be answered; keep the text.
                content = [block for block in content if block.get("type") != "tool_use"]
                history.append({"role": "assistant", "content": content or
                                [{"type": "text", "text": "…"}]})
                turn.note("chat.msg.cut_off", "warn")
                return
            history.append({"role": "assistant", "content": content})
            if stop == "pause_turn":
                continue
            calls = [block for block in content if block.get("type") == "tool_use"]
            if not calls:
                extra = turn.pull()
                if not extra:
                    return
                history.append({"role": "user",
                                "content": [{"type": "text", "text": text} for text in extra]})
                continue
            results = []
            for call in calls:
                if turn.cancelled:
                    raise Cancelled()
                if call.get("_broken"):
                    call.pop("_broken", None)
                    output, error = "The tool input was not valid JSON - send it again.", True
                else:
                    output, error = turn.run_tool(call.get("id", ""), call.get("name", ""),
                                                  call.get("input") or {})
                result = {"type": "tool_result", "tool_use_id": call.get("id", ""),
                          "content": output[:RESULT_LIMIT]}
                if error:
                    result["is_error"] = True
                results.append(result)
            # Interjections ride along after the results - tool results come first
            # in a message, that is the API's rule.
            history.append({"role": "user", "content": results +
                            [{"type": "text", "text": text} for text in turn.pull()]})
        raise BrainError("chat.msg.too_many_rounds", rounds=MAX_ROUNDS)
