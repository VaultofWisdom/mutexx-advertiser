"""
Mutexx Advertiser core: HTTP client, rate limiting, configuration, storage.

Deliberately WITHOUT external dependencies - the standard library only - so the app
runs with no pip install and still starts years from now.
"""

from __future__ import annotations

import gzip
import io
import json
import re
import os
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

APP_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _home() -> str:
    """Where configuration and data live.

    Two layouts, chosen so neither existing users nor installed copies break:

    * Portable - next to the app. Used when the app folder already holds a
      config.json (every copy run from source before 0.4) or a file named
      "portable" (a deliberately portable copy on a USB stick).
    * Installed - the per-user data folder, %LOCALAPPDATA%\\Mutexx Production\\
      Mutexx Advertiser on Windows. An app under C:\\Program Files cannot write
      next to itself, and credentials belong to the user, not to the machine.

    MUTEXX_ADVERTISER_HOME overrides both.
    """
    override = os.environ.get("MUTEXX_ADVERTISER_HOME", "").strip()
    if override:
        return override
    if (os.path.exists(os.path.join(APP_DIR, "config.json"))
            or os.path.exists(os.path.join(APP_DIR, "portable"))):
        return APP_DIR
    if os.name == "nt" and os.environ.get("LOCALAPPDATA"):
        return os.path.join(os.environ["LOCALAPPDATA"], "Mutexx Production",
                            "Mutexx Advertiser")
    base = os.environ.get("XDG_DATA_HOME") or os.path.join(
        os.path.expanduser("~"), ".local", "share")
    return os.path.join(base, "mutexx-advertiser")


HOME_DIR = _home()
DATA_DIR = os.path.join(HOME_DIR, "data")
PRODUCTS_DIR = os.path.join(DATA_DIR, "products")
CONFIG_PATH = os.path.join(HOME_DIR, "config.json")

os.makedirs(DATA_DIR, exist_ok=True)


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

DEFAULT_CONFIG: dict[str, Any] = {
    # Configuration version. Drives the one-off migration into product profiles.
    "schema_version": 0,
    # Your products. Every profile gets its own data folder; everything analysis,
    # strategy and drafts need lives there - see products.py.
    "products": [],
    "active_product": "",
    # Interface language. English by default; the switch lives in Settings.
    "ui_language": "en",
    # Deprecated: the old single-product configuration. Carried into a profile on
    # first start and never read again.
    "site": {
        "name": "Mein Produkt",
        "url": "https://example.com",
        "version": "1.0",
        "one_liner": "Kurzbeschreibung deines Produkts in einem Satz.",
        "reddit_username": "",
    },
    # How the app identifies itself on the network. An honest identifier is required -
    # faking a browser user agent breaks Reddit's rules.
    "user_agent": "MutexxAdvertiser/0.5 (research tool; contact: please-enter-your-own-address)",
    "request_delay_seconds": 1.3,
    # Limits of the scan. The keywords are NOT here but on the product - they come
    # from its profile and from the analysis (see analysis.merged_keywords).
    "discovery": {
        "max_communities": 140,
        "deep_scan_top_n": 70,
        "min_subscribers": 400,
        # Lemmy is a far smaller network. The same floor would filter out
        # practically everything there - including the specialist communities
        # that are the whole point of going.
        "lemmy_min_subscribers": 40,
    },
    # Channels the app may post to FULLY AUTOMATICALLY.
    # Only channels you own or where it is explicitly allowed - see the README.
    "auto_channels": {
        "discord_webhooks": [],
        "mastodon": {"instance": "", "access_token": ""},
    },
    # Reddit API (read-only). Register for free at reddit.com/prefs/apps - without
    # that, Reddit answers programmatic requests with 403 as a matter of course.
    # Fill in bot_username/bot_password only if Reddit rejects the client_credentials
    # flow. The data stays local in this file.
    "reddit": {"client_id": "", "client_secret": "", "bot_username": "", "bot_password": ""},
    # Optional: real AI drafts instead of templates.
    "anthropic": {"api_key": "", "model": "claude-opus-5-5"},
    "openai": {"api_key": "", "model": "gpt-6.1-sol"},
    "gemini": {"api_key": "", "model": "gemini-3.8-flash"},
    # Which of the three writes. Empty means: the first one with a key.
    "ai": {"provider": ""},
    # The chat column: which brain answers. "auto" = the Claude Code login if there
    # is one, else the first key (Claude, ChatGPT, Gemini); "off" = no chat.
    "chat": {"brain": "auto"},
    "safety": {
        # Hard brake: never propose more than N manual Reddit posts per day.
        "max_reddit_posts_per_day": 1,
        "min_days_between_same_subreddit": 45,
    },
}


def _deep_merge(base: dict, override: dict) -> dict:
    out = dict(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(out.get(key), dict):
            out[key] = _deep_merge(out[key], value)
        else:
            out[key] = value
    return out


# Configuration changes that must run exactly once. products.py registers itself
# here - core must not import products (circular import).
_MIGRATIONS: list[Any] = []


def register_migration(func: Any) -> None:
    if func not in _MIGRATIONS:
        _MIGRATIONS.append(func)


def _apply_migrations(config: dict) -> bool:
    return any([bool(migration(config)) for migration in _MIGRATIONS])


def _read_config_file() -> dict | None:
    """The stored configuration, or None when there is none to use.

    A file that exists but cannot be used must never look like "no configuration yet":
    the migration would then write the defaults over it, and the product profiles and
    keys in it would be gone. So a damaged file is set aside under another name, and a
    file that is merely locked (OneDrive, a virus scanner) is tried again and then
    reported instead of being replaced."""
    for attempt in range(5):
        try:
            with open(CONFIG_PATH, "r", encoding="utf-8") as handle:
                stored = json.load(handle)
        except FileNotFoundError:
            return None
        except ValueError:  # broken JSON, or bytes that are not UTF-8
            stored = None
        except OSError:
            if attempt == 4:
                raise
            time.sleep(0.1)
            continue
        if isinstance(stored, dict):
            return stored
        aside = f"{CONFIG_PATH}.damaged-{time.strftime('%Y%m%d-%H%M%S')}"
        _replace(CONFIG_PATH, aside)
        print(f"The configuration was damaged. It is kept as {aside}")
        return None
    return None


def load_config() -> dict:
    config = json.loads(json.dumps(DEFAULT_CONFIG))
    stored = _read_config_file()
    if stored is not None:
        config = _deep_merge(DEFAULT_CONFIG, stored)
    if _apply_migrations(config):
        save_config(config)
    elif not os.path.exists(CONFIG_PATH):
        save_config(config)
    return config


def save_config(config: dict) -> None:
    # Through a second file, like the product data: a write that is cut short leaves the
    # old configuration standing instead of half of the new one.
    _write_json(CONFIG_PATH, config)


# ---------------------------------------------------------------------------
# Storage - plain JSON files, so everything stays inspectable
# ---------------------------------------------------------------------------

_store_lock = threading.Lock()


def store_path(name: str) -> str:
    return os.path.join(DATA_DIR, f"{name}.json")


def load(name: str, default: Any) -> Any:
    path = store_path(name)
    if not os.path.exists(path):
        return json.loads(json.dumps(default))
    try:
        with open(path, "r", encoding="utf-8") as handle:
            return json.load(handle)
    except (json.JSONDecodeError, OSError):
        return json.loads(json.dumps(default))


def save(name: str, payload: Any) -> None:
    _write_json(store_path(name), payload)


def _replace(source: str, target: str) -> None:
    """os.replace that survives a brief lock - Windows refuses it while another program
    has the target open, which a sync client does for a moment after every write."""
    for attempt in range(10):
        try:
            os.replace(source, target)
            return
        except PermissionError:
            if attempt == 9:
                raise
            time.sleep(0.05)


def _write_json(path: str, payload: Any) -> None:
    with _store_lock:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as handle:
            json.dump(payload, handle, indent=2, ensure_ascii=False)
        _replace(tmp, path)


# -- Per-product storage ---------------------------------------------------
# Every product gets its own folder. Without that separation the safety catch counts
# one product's posts against the other product's daily limit.

def product_store_path(slug: str, name: str) -> str:
    return os.path.join(PRODUCTS_DIR, slug or "_ohne-produkt", f"{name}.json")


def load_product(slug: str, name: str, default: Any) -> Any:
    path = product_store_path(slug, name)
    if not os.path.exists(path):
        return json.loads(json.dumps(default))
    try:
        with open(path, "r", encoding="utf-8") as handle:
            return json.load(handle)
    except (json.JSONDecodeError, OSError):
        return json.loads(json.dumps(default))


def save_product(slug: str, name: str, payload: Any) -> None:
    _write_json(product_store_path(slug, name), payload)


def forget_product(slug: str) -> None:
    """Deletes a product's data folder. products.py clears the configuration."""
    folder = os.path.join(PRODUCTS_DIR, slug or "_ohne-produkt")
    if not slug or not os.path.isdir(folder):
        return
    for entry in os.listdir(folder):
        if entry.endswith(".json") or entry.endswith(".json.tmp"):
            os.remove(os.path.join(folder, entry))
    try:
        os.rmdir(folder)
    except OSError:
        pass


# ---------------------------------------------------------------------------
# HTTP with rate limiting, backoff and an honest identifier
# ---------------------------------------------------------------------------

class RateLimiter:
    """Serialises all outgoing requests per host with a fixed minimum pause."""

    def __init__(self, delay: float) -> None:
        self.delay = delay
        self._lock = threading.Lock()
        self._last: dict[str, float] = {}

    def wait(self, host: str) -> None:
        with self._lock:
            now = time.monotonic()
            earliest = self._last.get(host, 0.0) + self.delay
            if now < earliest:
                time.sleep(earliest - now)
            self._last[host] = time.monotonic()


_limiter = RateLimiter(DEFAULT_CONFIG["request_delay_seconds"])


def set_delay(seconds: float) -> None:
    _limiter.delay = max(0.5, float(seconds))


class HttpError(Exception):
    def __init__(self, status: int, message: str) -> None:
        super().__init__(f"HTTP {status}: {message}")
        self.status = status


def fetch(
    url: str,
    *,
    user_agent: str,
    method: str = "GET",
    data: bytes | None = None,
    headers: dict[str, str] | None = None,
    timeout: int = 25,
    retries: int = 3,
    polite: bool = True,
) -> tuple[int, bytes]:
    """One HTTP request with rate limiting and backoff. Returns (status, body).

    polite=False skips the per-host pause. Only for our own backend (the Mutexx
    account): the pause exists for other people's sites, and a sync of seven
    files should not take ten seconds because of it."""
    host = urllib.parse.urlparse(url).netloc
    base_headers = {
        "User-Agent": user_agent,
        "Accept-Encoding": "gzip",
        "Accept": "application/json, text/html;q=0.8, */*;q=0.5",
    }
    if headers:
        base_headers.update(headers)

    last_error: Exception | None = None
    for attempt in range(retries):
        if polite:
            _limiter.wait(host)
        request = urllib.request.Request(url, data=data, headers=base_headers, method=method)
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                raw = response.read()
                if response.headers.get("Content-Encoding") == "gzip":
                    raw = gzip.GzipFile(fileobj=io.BytesIO(raw)).read()
                return response.status, raw
        except urllib.error.HTTPError as error:
            body = b""
            try:
                body = error.read()
                # Error responses come gzipped too - otherwise the message is
                # nothing but mojibake instead of the actual reason.
                if error.headers.get("Content-Encoding") == "gzip" and body:
                    body = gzip.GzipFile(fileobj=io.BytesIO(body)).read()
            except Exception:  # noqa: BLE001 - the error body is optional
                pass
            # 429/5xx: wait politely and retry. 403/404: give up immediately.
            if error.code in (429, 500, 502, 503, 504) and attempt < retries - 1:
                time.sleep(min(30, 2 ** (attempt + 2)))
                last_error = error
                continue
            return error.code, body
        except (urllib.error.URLError, TimeoutError, OSError) as error:
            last_error = error
            if attempt < retries - 1:
                time.sleep(2 ** (attempt + 1))
                continue
    raise HttpError(0, f"Network error for {url}: {last_error}")


def fetch_json(url: str, *, user_agent: str, **kwargs: Any) -> Any:
    status, body = fetch(url, user_agent=user_agent, **kwargs)
    if status != 200:
        raise HttpError(status, url)
    try:
        return json.loads(body.decode("utf-8", "replace"))
    except json.JSONDecodeError as error:
        raise HttpError(status, f"No valid JSON response from {url}: {error}") from error




def post_json(url: str, payload: dict, *, user_agent: str, headers: dict[str, str] | None = None,
              timeout: int = 25) -> tuple[int, str]:
    body = json.dumps(payload).encode("utf-8")
    all_headers = {"Content-Type": "application/json"}
    if headers:
        all_headers.update(headers)
    status, raw = fetch(url, user_agent=user_agent, method="POST", data=body,
                        headers=all_headers, timeout=timeout, retries=2)
    return status, raw.decode("utf-8", "replace")


# ---------------------------------------------------------------------------
# AI - the one place every module talks to a language model through
# ---------------------------------------------------------------------------
# Three providers, one contract: a system text and a task go in, one JSON object
# comes out, and every failure is a ClaudeError with a catalogue key. The five
# modules that write (analysis, strategy, seeds, assets, drafts) never know which
# provider answered.

DEFAULT_MODEL = "claude-opus-5-5"

AI_PROVIDERS: dict[str, dict[str, str]] = {
    "anthropic": {"name": "Anthropic Claude", "model": DEFAULT_MODEL},
    "openai": {"name": "OpenAI", "model": "gpt-6.1-sol"},
    "gemini": {"name": "Google Gemini", "model": "gemini-3.8-flash"},
}

# Models that accept the server-side refusal fallback. On these a declined request
# is re-run on Anthropic's recommended substitute inside the same call instead of
# coming back empty. Any other model gets the plain request - sending the
# parameter to a model that does not know it would turn every call into a 400.
_FALLBACK_MODELS = {"claude-opus-5-5", "claude-opus-5", "claude-fable-5-1", "claude-sonnet-5-5"}


class ClaudeError(ValueError):
    """The model answered, but not with something usable. Carries a catalogue key."""

    def __init__(self, key: str, **params: Any) -> None:
        from . import i18n  # late: i18n is pure data, but keep core import-light
        super().__init__(i18n.t(key, **params))
        self.key = key
        self.params = params


def _key(config: dict, provider: str) -> str:
    return str(((config.get(provider) or {}).get("api_key")) or "").strip()


def ai_provider(config: dict) -> str:
    """The provider that writes: the one chosen in Settings if it has a key,
    otherwise the first one that has a key, otherwise the chosen one."""
    chosen = str((config.get("ai") or {}).get("provider") or "").strip()
    if chosen in AI_PROVIDERS and _key(config, chosen):
        return chosen
    for provider in AI_PROVIDERS:
        if _key(config, provider):
            return provider
    return chosen if chosen in AI_PROVIDERS else "anthropic"


def ai_ready(config: dict) -> bool:
    """Can anything write? A key for some provider - or the chat route, where the
    user is the transport."""
    if (config.get("ai") or {}).get("route") == "chat":
        return True
    return bool(_key(config, ai_provider(config)))


def ai_source(config: dict) -> str:
    """What to record as the author of generated copy."""
    route = (config.get("ai") or {}).get("route")
    if route == "chat":
        # Prefixed: "gemini" is the API, "chat_gemini" the user's own chat.
        return "chat_" + ((config.get("ai") or {}).get("service") or "claudeai")
    return ai_provider(config)


def ask_ai_json(config: dict, system: str, prompt: str, *, max_tokens: int = 16000) -> dict:
    """One request, one JSON object back - from whichever provider is set up.

    Raw HTTP rather than SDKs on purpose: the app's promise is that it runs on the
    standard library alone. Common to all three: the model comes from Settings, the
    timeout is minutes rather than the 25 seconds a forum page gets, and a refusal
    or a cut-off answer is reported as such instead of as "no JSON found".

    Inside claude_ai_capture() / claude_ai_answer() nothing is sent: the request is
    handed out for the user to paste into a chat, or the answer they pasted back is
    returned. See there.
    """
    route = _claude_route.get()
    if route is not None:
        mode, answer = route
        if mode == "capture":
            raise PromptCaptured(system, prompt)
        return answer

    provider = ai_provider(config)
    key = _key(config, provider)
    if not key:
        raise ClaudeError("error.no_api_key")
    model = str((config.get(provider) or {}).get("model") or "").strip() \
        or AI_PROVIDERS[provider]["model"]
    ua = config.get("user_agent", "MutexxAdvertiser")
    if provider == "openai":
        return _ask_openai(key, model, system, prompt, ua)
    if provider == "gemini":
        return _ask_gemini(key, model, system, prompt, ua)
    return _ask_anthropic(key, model, system, prompt, ua, max_tokens)


# Kept for the modules and tests written before there was more than one provider.
ask_claude_json = ask_ai_json


def _failed(provider: str, status: int, raw: str) -> "ClaudeError":
    return ClaudeError("error.ai_status", provider=AI_PROVIDERS[provider]["name"],
                       status=status, detail=raw[:300])


def _ask_anthropic(key: str, model: str, system: str, prompt: str, ua: str,
                   max_tokens: int) -> dict:
    # The budget is generous: current models think before they answer, and that
    # thinking is drawn from max_tokens - a tight limit cuts the JSON in half.
    payload: dict[str, Any] = {
        "model": model,
        "max_tokens": max_tokens,
        "system": system,
        "messages": [{"role": "user", "content": prompt}],
    }
    headers = {"x-api-key": key, "anthropic-version": "2023-06-01"}
    if model in _FALLBACK_MODELS:
        payload["fallbacks"] = "default"
        headers["anthropic-beta"] = "server-side-fallback-2026-07-01"
    status, raw = post_json("https://api.anthropic.com/v1/messages", payload,
                            user_agent=ua, headers=headers, timeout=300)
    if status != 200:
        raise _failed("anthropic", status, raw)
    response = json.loads(raw)
    if response.get("stop_reason") == "refusal":
        raise ClaudeError("error.api_refused")
    text = "".join(block.get("text", "") for block in response.get("content", [])
                   if block.get("type") == "text")
    if response.get("stop_reason") == "max_tokens" and not re.search(r"\{.*\}", text, re.S):
        raise ClaudeError("error.api_truncated")
    return parse_claude_text(text)


def _ask_openai(key: str, model: str, system: str, prompt: str, ua: str) -> dict:
    """OpenAI's Responses API. No output format parameter: the instructions ask for
    JSON and the parser finds it - one request shape that works on every model."""
    payload = {"model": model, "instructions": system, "input": prompt}
    status, raw = post_json("https://api.openai.com/v1/responses", payload, user_agent=ua,
                            headers={"Authorization": f"Bearer {key}"}, timeout=300)
    if status != 200:
        raise _failed("openai", status, raw)
    response = json.loads(raw)
    texts: list[str] = []
    refused = False
    for item in response.get("output") or []:
        for part in item.get("content") or []:
            if part.get("type") == "output_text":
                texts.append(part.get("text") or "")
            elif part.get("type") == "refusal":
                refused = True
    text = "".join(texts)
    if refused and not text.strip():
        raise ClaudeError("error.api_refused")
    if response.get("status") == "incomplete" and not re.search(r"\{.*\}", text, re.S):
        raise ClaudeError("error.api_truncated")
    return parse_claude_text(text)


def _ask_gemini(key: str, model: str, system: str, prompt: str, ua: str) -> dict:
    """Gemini's generateContent. The key travels in a header, not in the URL, so it
    never ends up in a log line."""
    url = ("https://generativelanguage.googleapis.com/v1beta/models/"
           f"{urllib.parse.quote(model, safe='-._')}:generateContent")
    payload = {
        "systemInstruction": {"parts": [{"text": system}]},
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {"responseMimeType": "application/json"},
    }
    status, raw = post_json(url, payload, user_agent=ua, headers={"x-goog-api-key": key},
                            timeout=300)
    if status != 200:
        raise _failed("gemini", status, raw)
    response = json.loads(raw)
    if (response.get("promptFeedback") or {}).get("blockReason"):
        raise ClaudeError("error.api_refused")
    candidates = response.get("candidates") or []
    if not candidates:
        raise ClaudeError("error.no_json")
    candidate = candidates[0]
    text = "".join(part.get("text", "") for part in (candidate.get("content") or {}).get("parts", [])
                   if not part.get("thought"))
    reason = candidate.get("finishReason")
    if reason in ("SAFETY", "PROHIBITED_CONTENT", "BLOCKLIST", "SPII") and not text.strip():
        raise ClaudeError("error.api_refused")
    if reason == "MAX_TOKENS" and not re.search(r"\{.*\}", text, re.S):
        raise ClaudeError("error.api_truncated")
    return parse_claude_text(text)


def parse_claude_text(text: str) -> dict:
    """The JSON object in a model's answer - from the API, or pasted from claude.ai,
    where it usually arrives in a code block with a sentence before it."""
    match = re.search(r"\{.*\}", text or "", re.S)
    if not match:
        raise ClaudeError("error.no_json")
    try:
        parsed = json.loads(match.group(0))
    except json.JSONDecodeError as error:
        raise ClaudeError("error.no_json") from error
    if not isinstance(parsed, dict):
        raise ClaudeError("error.no_json")
    return parsed


# ---------------------------------------------------------------------------
# The claude.ai route - with the user's own Claude subscription
# ---------------------------------------------------------------------------
# Anthropic does not allow third-party products to sign people in with their
# claude.ai account or to spend their subscription for them. What is allowed is the
# obvious thing: the user takes the request to claude.ai themselves, in Anthropic's
# own interface, and brings the answer back. The app prepares both ends.
#
# Nothing in the five modules that write with Claude knows about this. They build
# their request and call ask_claude_json as always; inside claude_ai_capture() that
# call stops with the finished request, inside claude_ai_answer() it returns the
# pasted answer. Everything around it - what goes into the request, the character
# limits, the checks on what comes back - is the same code path as the API's, so the
# two routes cannot drift apart.

import contextlib  # noqa: E402
import contextvars  # noqa: E402

_claude_route: contextvars.ContextVar = contextvars.ContextVar("claude_route", default=None)


class PromptCaptured(BaseException):
    """Carries the finished request out of a module. A BaseException on purpose: the
    modules catch Exception to fall back on their templates, and this must pass
    through them untouched."""

    def __init__(self, system: str, prompt: str) -> None:
        super().__init__("prompt captured")
        self.system = system
        self.prompt = prompt


# The modules check for an API key before they build a request. On the claude.ai
# route there is none and none is needed - this stands in for it, and since the
# request is never sent, it never leaves the process.
CLAUDE_AI_KEY = "claude.ai"


def claude_ai_config(config: dict, service: str = "claudeai") -> dict:
    copy = json.loads(json.dumps(config))
    copy.setdefault("ai", {}).update({"route": "chat", "service": service})
    # Older module code may still look for a key; the stand-in never leaves the
    # process because the request is never sent.
    copy.setdefault("anthropic", {})["api_key"] = copy["anthropic"].get("api_key") or CLAUDE_AI_KEY
    return copy


@contextlib.contextmanager
def claude_ai_capture():
    token = _claude_route.set(("capture", None))
    try:
        yield
    finally:
        _claude_route.reset(token)


@contextlib.contextmanager
def claude_ai_answer(parsed: dict):
    token = _claude_route.set(("answer", parsed))
    try:
        yield
    finally:
        _claude_route.reset(token)


def claude_ai_text(system: str, prompt: str) -> str:
    """One message for claude.ai: the instructions, the task, and the reminder that
    only the JSON is wanted - a chat answer likes to explain itself first."""
    return (f"{system.strip()}\n\n---\n\n{prompt.strip()}\n\n---\n\n"
            "Answer with the JSON object only - no explanation before or after it.")
