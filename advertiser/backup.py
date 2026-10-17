"""
Backup and restore: everything the app knows about your products, in one file.

What goes in: every product profile with its working data (seed lists, analysis,
strategy, assets, communities, the prepared campaign, the history) and the settings
that are not secrets (language, scan limits, safety catch, chosen AI provider and
models).

What never goes in: API keys, the Reddit secret and password, the Mastodon token,
Discord webhooks, the account session. A backup file gets mailed, synced, left on a
stick - it must not be a key ring. After a restore on a new computer the keys are
entered once more.

Restoring adds products that are not there and replaces the ones that are (matched by
their slug). Products not in the file are left alone.
"""

from __future__ import annotations

import re
import time
from typing import Any

from . import __version__, core, products

FORMAT = "mutexx-advertiser-backup"
VERSION = 1
DATA_FILES = ("seeds", "analysis", "strategy", "assets", "communities", "queue", "history")

# Settings that travel. Everything else in config.json stays on this computer.
_SETTINGS = ("ui_language", "request_delay_seconds", "discovery", "safety")
_MODEL_ONLY = ("anthropic", "openai", "gemini")

_SLUG = re.compile(r"^[a-z0-9][a-z0-9-]{0,62}$")


class BackupError(ValueError):
    def __init__(self, key: str, **params: Any) -> None:
        super().__init__(key)
        self.key = key
        self.params = params


def export(config: dict) -> dict:
    settings: dict[str, Any] = {key: config[key] for key in _SETTINGS if key in config}
    settings["ai"] = {"provider": (config.get("ai") or {}).get("provider", "")}
    for provider in _MODEL_ONLY:
        settings[provider] = {"model": (config.get(provider) or {}).get("model", "")}
    bundle: dict[str, Any] = {
        "format": FORMAT,
        "version": VERSION,
        "app_version": __version__,
        "created_at": int(time.time()),
        "settings": settings,
        "active_product": config.get("active_product", ""),
        "products": [],
    }
    for product in products.all_products(config):
        slug = product.get("slug", "")
        if not slug:
            continue
        data = {name: core.load_product(slug, name, None) for name in DATA_FILES}
        bundle["products"].append({"profile": product,
                                   "data": {k: v for k, v in data.items() if v is not None}})
    return bundle


def inspect(bundle: Any) -> dict:
    """Checks a file before anything is written, and says what it holds."""
    if not isinstance(bundle, dict) or bundle.get("format") != FORMAT:
        raise BackupError("backup.not_a_backup")
    if int(bundle.get("version") or 0) > VERSION:
        raise BackupError("backup.too_new", version=bundle.get("app_version", "?"))
    items = bundle.get("products")
    if not isinstance(items, list):
        raise BackupError("backup.not_a_backup")
    names = []
    for item in items:
        profile = (item or {}).get("profile") if isinstance(item, dict) else None
        if not isinstance(profile, dict) or not _SLUG.match(str(profile.get("slug", ""))):
            # The slug becomes a folder name; anything else could point outside the
            # data folder.
            raise BackupError("backup.bad_product")
        names.append(profile.get("name") or profile["slug"])
    return {"products": names, "created_at": bundle.get("created_at", 0),
            "app_version": bundle.get("app_version", "")}


def restore(config: dict, bundle: dict) -> dict:
    summary = inspect(bundle)
    existing = {product.get("slug") for product in products.all_products(config)}
    added = replaced = 0
    current = products.all_products(config)
    for item in bundle["products"]:
        profile = dict(item["profile"])
        slug = profile["slug"]
        current = [product for product in current if product.get("slug") != slug] + [profile]
        if slug in existing:
            replaced += 1
            core.forget_product(slug)
        else:
            added += 1
        for name, payload in (item.get("data") or {}).items():
            if name in DATA_FILES:
                core.save_product(slug, name, payload)
    config["products"] = current
    settings = bundle.get("settings") or {}
    for key in _SETTINGS:
        if key in settings:
            config[key] = settings[key]
    if isinstance(settings.get("ai"), dict) and settings["ai"].get("provider") in ("", *_MODEL_ONLY):
        config.setdefault("ai", {})["provider"] = settings["ai"]["provider"]
    for provider in _MODEL_ONLY:
        model = (settings.get(provider) or {}).get("model")
        if isinstance(model, str) and model:
            config.setdefault(provider, {})["model"] = model
    wanted = bundle.get("active_product")
    if wanted in {product.get("slug") for product in current}:
        config["active_product"] = wanted
    elif not config.get("active_product") and current:
        config["active_product"] = current[0]["slug"]
    core.save_config(config)
    return {**summary, "added": added, "replaced": replaced}
