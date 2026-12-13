"""
What the three API brains share: one request function on the standard library, and
one translation of HTTP failures into messages a person can act on.

Not core.post_json on purpose: that one goes through the rate limiter the scan uses
to be polite to forums (1.3 seconds between requests), and a chat that waits a second
and a half before every round feels broken. It also cannot be interrupted, and the
stop button has to work.
"""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from typing import Any

from . import BrainError

PROVIDER_NAMES = {"anthropic": "Claude API", "openai": "ChatGPT (OpenAI)", "gemini": "Gemini (Google)"}


def failure(provider: str, status: int, body: str, model: str = "") -> BrainError:
    """An HTTP failure as a catalogue message. The body is cut short: it can quote the
    request back, and the column is not the place for a wall of JSON."""
    name = PROVIDER_NAMES.get(provider, provider)
    lowered = (body or "").lower()
    if status in (401, 403) or "api_key_invalid" in lowered or "invalid x-api-key" in lowered:
        return BrainError("chat.msg.key_rejected", provider=name)
    if "credit balance" in lowered or "insufficient_quota" in lowered or "billing" in lowered:
        return BrainError("chat.msg.no_credit", provider=name)
    if status == 429:
        return BrainError("chat.msg.rate_limited", provider=name)
    if status == 404:
        return BrainError("chat.msg.model_unknown", provider=name, model=model or "?")
    if status in (500, 502, 503, 529) or "overloaded" in lowered:
        return BrainError("chat.msg.overloaded", provider=name)
    if status == 0:
        return BrainError("chat.msg.offline", provider=name, error=(body or "")[:200])
    return BrainError("chat.msg.api_status", provider=name, status=status,
                      detail=" ".join((body or "").split())[:240])


def open_request(provider: str, url: str, headers: dict[str, str], body: Any = None,
                 *, timeout: int = 600, user_agent: str = "MutexxAdvertiser", model: str = ""):
    """Opens the request and returns the live response - the caller reads it, as a
    whole or line by line. Closing it from another thread is how a turn is stopped."""
    data = json.dumps(body).encode("utf-8") if body is not None else None
    request = urllib.request.Request(
        url, data=data, method="POST" if body is not None else "GET",
        headers={"Content-Type": "application/json", "User-Agent": user_agent, **headers})
    try:
        return urllib.request.urlopen(request, timeout=timeout)  # noqa: S310 - fixed https hosts
    except urllib.error.HTTPError as error:
        raise failure(provider, error.code, error.read().decode("utf-8", "replace"), model) from None
    except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as error:
        raise failure(provider, 0, str(getattr(error, "reason", error)), model) from None


def request_json(provider: str, url: str, headers: dict[str, str], body: Any = None,
                 *, timeout: int = 600, user_agent: str = "MutexxAdvertiser", model: str = "") -> dict:
    response = open_request(provider, url, headers, body, timeout=timeout,
                            user_agent=user_agent, model=model)
    try:
        raw = response.read()
    except (OSError, ValueError) as error:
        raise failure(provider, 0, str(error), model) from None
    finally:
        response.close()
    try:
        parsed = json.loads(raw.decode("utf-8"))
    except (ValueError, UnicodeDecodeError) as error:
        raise failure(provider, 0, f"unreadable answer: {error}", model) from None
    return parsed if isinstance(parsed, dict) else {}
