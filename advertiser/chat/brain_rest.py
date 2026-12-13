"""
ChatGPT and Gemini through the keys from Settings -> AI.

Same instruction, same tools as Claude; the schemas go out flattened, because not
every provider resolves references. One round = one request: the answer comes as a
whole, so the column shows each round's text when it is there rather than word by
word (the Claude brains stream).

The model is the one set in Settings for the provider. An empty field means the
strongest general model the key may use, read from the provider's model list -
which costs nothing, and is also what "Check" in Settings does.
"""

from __future__ import annotations

import json
import re
import urllib.parse
from typing import Any

from .. import core
from . import BrainError, instruction, net, tools

OPENAI = "https://api.openai.com/v1"
GEMINI = "https://generativelanguage.googleapis.com/v1beta"
MAX_ROUNDS = 40
RESULT_LIMIT = 60000
FALLBACK_MODEL = {"openai": "gpt-6.1-sol", "gemini": "gemini-3.8-pro"}


def _headers(provider: str, key: str) -> dict[str, str]:
    # Gemini's key in a header, never in the URL - a URL ends up in logs.
    return {"Authorization": f"Bearer {key}"} if provider == "openai" else {"x-goog-api-key": key}


def _version(text: str) -> tuple:
    return tuple(int(number) for number in re.findall(r"\d+", text)[:3])


def usable_models(provider: str, key: str, user_agent: str = "MutexxAdvertiser") -> list[str]:
    """General chat models this key may use, strongest first."""
    if not key:
        raise BrainError("chat.msg.no_key")
    if provider == "openai":
        listed = net.request_json(provider, OPENAI + "/models", _headers(provider, key),
                                  timeout=30, user_agent=user_agent)
        ids = [str(item.get("id", "")) for item in listed.get("data") or []]
        skip = ("mini", "nano", "audio", "realtime", "search", "transcribe", "tts", "image",
                "codex", "chat-latest")
        flagship = sorted((i for i in ids if re.fullmatch(r"gpt-\d+(\.\d+)?", i)),
                          key=_version, reverse=True)
        general = sorted((i for i in ids if i.startswith("gpt-") and i not in flagship
                          and not any(word in i for word in skip)
                          and not re.search(r"\d{4}-\d\d", i)), key=_version, reverse=True)
        return flagship + general
    listed = net.request_json(provider, GEMINI + "/models?pageSize=200", _headers(provider, key),
                              timeout=30, user_agent=user_agent)
    names = [str(item.get("name", "")).removeprefix("models/") for item in listed.get("models") or []
             if "generateContent" in (item.get("supportedGenerationMethods") or [])]
    usable = [name for name in names if name.startswith("gemini-") and not any(
        word in name for word in ("tts", "image", "embedding", "live", "audio", "lite", "exp",
                                  "learnlm", "computer"))]
    # Pro before Flash, stable before preview, then the highest version.
    return sorted(usable, key=lambda name: ("-pro" in name, "preview" not in name, _version(name)),
                  reverse=True)


def pick_model(provider: str, key: str, user_agent: str = "MutexxAdvertiser") -> str:
    usable = usable_models(provider, key, user_agent)
    return usable[0] if usable else FALLBACK_MODEL[provider]


class RestBrain:
    provider = ""

    def __init__(self, conversation: Any, config: dict) -> None:
        self.conversation = conversation
        self.key = core._key(config, self.provider)
        self.model = str((config.get(self.provider) or {}).get("model") or "").strip()
        self.user_agent = config.get("user_agent", "MutexxAdvertiser")
        self.response = None

    def stop(self) -> None:
        response = self.response
        if response is not None:
            try:
                response.close()
            except Exception:  # noqa: BLE001
                pass

    def _post(self, url: str, body: dict) -> dict:
        self.response = net.open_request(self.provider, url, _headers(self.provider, self.key), body,
                                         user_agent=self.user_agent, model=self.model)
        try:
            raw = self.response.read()
        except (OSError, ValueError, AttributeError) as error:
            raise net.failure(self.provider, 0, str(error), self.model) from None
        finally:
            self.response.close()
            self.response = None
        try:
            parsed = json.loads(raw.decode("utf-8"))
        except (ValueError, UnicodeDecodeError) as error:
            raise net.failure(self.provider, 0, f"unreadable answer: {error}", self.model) from None
        return parsed if isinstance(parsed, dict) else {}

    def run(self, turn: Any, prompt: str) -> None:
        if not self.key:
            raise BrainError("chat.msg.no_key")
        if not self.model:
            self.model = pick_model(self.provider, self.key, self.user_agent)
        history = self.conversation.histories.setdefault(self.provider, [])
        mark = len(history)
        try:
            self._loop(turn, history, prompt)
        except BaseException:
            # Half a round would break the next request; the app keeps what it did.
            del history[mark:]
            raise
        if turn.cancelled:
            del history[mark:]

    def _loop(self, turn: Any, history: list, prompt: str) -> None:  # pragma: no cover
        raise NotImplementedError


class OpenAIBrain(RestBrain):
    """Chat Completions with function calls."""
    provider = "openai"

    def _loop(self, turn: Any, history: list, prompt: str) -> None:
        history.append({"role": "user", "content": prompt})
        for _round in range(MAX_ROUNDS):
            if turn.cancelled:
                return
            reply = self._post(OPENAI + "/chat/completions", {
                "model": self.model,
                "messages": [{"role": "system", "content": instruction()}] + history,
                "tools": tools.openai_tools(),
            })
            choices = reply.get("choices") or []
            if not choices:
                raise BrainError("chat.msg.empty_answer", provider=net.PROVIDER_NAMES[self.provider])
            message = choices[0].get("message") or {}
            if message.get("refusal") and not message.get("tool_calls"):
                raise BrainError("chat.msg.refused")
            history.append({key: value for key, value in message.items()
                            if key in ("role", "content", "tool_calls")})
            turn.text(str(message.get("content") or ""))
            calls = message.get("tool_calls") or []
            for call in calls:
                if turn.cancelled:
                    return
                function = call.get("function") or {}
                try:
                    arguments = json.loads(function.get("arguments") or "{}")
                except ValueError:
                    output, _error = "The arguments were not valid JSON - send them again.", True
                else:
                    output, _error = turn.run_tool(call.get("id", ""), function.get("name", ""),
                                                   arguments if isinstance(arguments, dict) else {})
                history.append({"role": "tool", "tool_call_id": call.get("id", ""),
                                "content": output[:RESULT_LIMIT]})
            asked = turn.pull()
            for text in asked:
                history.append({"role": "user", "content": text})
            if not calls and not asked:
                if choices[0].get("finish_reason") == "length":
                    turn.note("chat.msg.cut_off", "warn")
                return
        raise BrainError("chat.msg.too_many_rounds", rounds=MAX_ROUNDS)


class GeminiBrain(RestBrain):
    """generateContent with function calls. The model's content goes back into the
    history unchanged: Gemini attaches a thought signature to its function calls that
    has to come back with them."""
    provider = "gemini"

    def _loop(self, turn: Any, history: list, prompt: str) -> None:
        history.append({"role": "user", "parts": [{"text": prompt}]})
        url = f"{GEMINI}/models/{urllib.parse.quote(self.model, safe='-._')}:generateContent"
        for _round in range(MAX_ROUNDS):
            if turn.cancelled:
                return
            reply = self._post(url, {"systemInstruction": {"parts": [{"text": instruction()}]},
                                     "contents": history, "tools": tools.gemini_tools()})
            candidates = reply.get("candidates") or []
            if not candidates:
                if (reply.get("promptFeedback") or {}).get("blockReason"):
                    raise BrainError("chat.msg.refused")
                raise BrainError("chat.msg.empty_answer", provider=net.PROVIDER_NAMES[self.provider])
            content = candidates[0].get("content") or {}
            parts = content.get("parts") or []
            if not parts:
                # A turn without parts would be refused on the next request - it does
                # not go into the history.
                reason = candidates[0].get("finishReason", "?")
                if reason in ("SAFETY", "PROHIBITED_CONTENT", "BLOCKLIST", "SPII"):
                    raise BrainError("chat.msg.refused")
                raise BrainError("chat.msg.empty_answer", provider=net.PROVIDER_NAMES[self.provider])
            history.append({**content, "role": content.get("role") or "model"})
            said = "\n".join(part["text"] for part in parts
                             if part.get("text") and not part.get("thought")).strip()
            turn.text(said)
            calls = [part["functionCall"] for part in parts if "functionCall" in part]
            answers: list[dict] = []
            for number, call in enumerate(calls):
                if turn.cancelled:
                    return
                call_id = call.get("id") or f"{call.get('name')}-{len(history)}-{number}"
                output, _error = turn.run_tool(call_id, call.get("name", ""), call.get("args") or {})
                response = {"name": call.get("name", ""), "response": {"result": output[:RESULT_LIMIT]}}
                if call.get("id"):
                    response["id"] = call["id"]
                answers.append({"functionResponse": response})
            answers += [{"text": text} for text in turn.pull()]
            if not answers:
                if candidates[0].get("finishReason") == "MAX_TOKENS":
                    turn.note("chat.msg.cut_off", "warn")
                return
            history.append({"role": "user", "parts": answers})
        raise BrainError("chat.msg.too_many_rounds", rounds=MAX_ROUNDS)
