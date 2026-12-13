"""
propose_action - everything that cannot be taken back, behind the user's click.

A brain proposes; the column shows a card with what would happen and two buttons;
only the click runs it, here in the app process, through the same functions the
interface buttons use. Three rules make the card trustworthy:

  * The names on the card come from the app's own data - the product name from
    the configuration, the community from the scan, the channels from Settings.
    Never from the brain's text: a brain talked into something by a web page could
    otherwise describe one target and hit another.
  * What gets published is shown in full on the card. What the user reads is what
    goes out.
  * The card acts on the product it was proposed for, even if the user has switched
    products since, and checks again at the click that its target still exists.
"""

from __future__ import annotations

import threading
import time
import traceback
import uuid
from typing import Any

from .. import account, core, i18n, products, rules

KINDS = ("publish_to_owned_channels", "mark_posted", "remove_from_campaign",
         "replace_campaign", "delete_product", "change_safety", "delete_synced_data")
PLATFORMS = ["reddit", "lemmy", "forum", "hackernews", "lobsters"]


class ActionError(Exception):
    pass


def _owned_channels(config: dict) -> list[str]:
    channels = config.get("auto_channels") or {}
    names = [(hook.get("name") if isinstance(hook, dict) else "") or "Discord"
             for hook in channels.get("discord_webhooks") or []]
    mastodon = channels.get("mastodon") or {}
    if mastodon.get("instance") and mastodon.get("access_token"):
        names.append(f"Mastodon ({mastodon['instance']})")
    return names


def _line(label: str, text: Any = "") -> dict:
    """One line of the card: a label key and a value - plain text or a message."""
    return {"label": i18n.message(label), "text": text}


def _queue_item(slug: str, community_id: str) -> dict | None:
    return next((item for item in core.load_product(slug, "queue", [])
                 if item.get("community_id") == community_id), None)


def _community(slug: str, community_id: str) -> dict | None:
    return next((entry for entry in core.load_product(slug, "communities", [])
                 if entry.get("id") == community_id), None)


def _prepare(kind: str, config: dict, slug: str, args: dict) -> tuple[dict, list[dict]]:
    """Validates a proposal and builds the card's lines from the app's data."""
    product = products.get(config, slug) or {}
    if kind == "publish_to_owned_channels":
        names = _owned_channels(config)
        if not names:
            raise ActionError("No owned channels are set up (Settings -> Channels).")
        title, body = str(args.get("title") or "").strip(), str(args.get("body") or "").strip()
        if not (title or body):
            raise ActionError("publish_to_owned_channels needs title and/or body.")
        return ({"title": title, "body": body},
                [_line("chat.action.line.channels", ", ".join(names)),
                 _line("chat.action.line.product", product.get("name", "")),
                 _line("chat.action.line.text", (title + "\n\n" + body).strip())])
    if kind in ("mark_posted", "remove_from_campaign"):
        community_id = str(args.get("community_id") or "")
        item = _queue_item(slug, community_id)
        entry = _community(slug, community_id)
        if kind == "remove_from_campaign" and not item:
            raise ActionError("That community is not in the campaign.")
        if not (item or entry):
            raise ActionError("Unknown community_id.")
        name = (entry or {}).get("name") or (item or {}).get("community") or community_id
        lines = [_line("chat.action.line.community", name),
                 _line("chat.action.line.product", product.get("name", ""))]
        if item:
            lines.append(_line("chat.action.line.post", item.get("title", "")))
        return {"community_id": community_id}, lines
    if kind == "replace_campaign":
        mode = args.get("mode") if args.get("mode") in ("prepare", "full_run") else "prepare"
        queue = core.load_product(slug, "queue", [])
        try:
            limit = max(1, min(100, int(args.get("limit") or 25)))
        except (TypeError, ValueError):
            limit = 25
        return ({"mode": mode, "limit": limit, "green_only": bool(args.get("green_only"))},
                [_line("chat.action.line.product", product.get("name", "")),
                 _line("chat.action.line.mode", i18n.message(f"chat.action.mode.{mode}")),
                 _line("chat.action.line.discarded", str(len(queue)))])
    if kind == "delete_product":
        target = str(args.get("slug") or slug)
        found = products.get(config, target)
        if not found:
            raise ActionError("No such product.")
        return ({"slug": target},
                [_line("chat.action.line.product", found.get("name", "")),
                 _line("chat.action.line.lost", i18n.message(
                     "chat.action.lost", communities=len(core.load_product(target, "communities", [])),
                     posts=len(core.load_product(target, "history", []))))])
    if kind == "change_safety":
        current = config.get("safety") or {}
        wanted: dict[str, int] = {}
        lines = []
        for key in ("max_reddit_posts_per_day", "min_days_between_same_subreddit"):
            if args.get(key) is None:
                continue
            try:
                value = max(0, int(args[key]))
            except (TypeError, ValueError):
                raise ActionError(f"{key} must be a whole number.") from None
            if value != current.get(key):
                wanted[key] = value
                lines.append(_line(f"chat.action.line.{key}", f"{current.get(key)} → {value}"))
        if not wanted:
            raise ActionError("No change to the safety catch given.")
        return wanted, lines
    if kind == "delete_synced_data":
        if not account.summary().get("signed_in"):
            raise ActionError("Not signed in - there is nothing synced to delete.")
        return {}, [_line("chat.action.line.synced", i18n.message("chat.action.synced"))]
    raise ActionError("Unknown action.")


def propose(ctx: Any, args: dict) -> dict:
    from . import conversation
    kind = args.get("action")
    if kind not in KINDS:
        raise ActionError("Unknown action.")
    if not ctx.slug and kind not in ("change_safety", "delete_synced_data"):
        raise ActionError("No product yet.")
    params, lines = _prepare(kind, ctx.config, ctx.slug, args)
    chat = conversation()
    with chat.lock:
        # The same proposal twice is one card.
        for entry in chat.entries:
            if (entry.get("kind") == "action" and entry.get("state") == "open"
                    and entry.get("action") == kind and entry.get("params") == params
                    and entry.get("product") in (ctx.slug, params.get("slug"))):
                return entry
        return chat.add_action({
            "action_id": uuid.uuid4().hex[:16],
            "action": kind,
            "params": params,
            "product": params.get("slug") if kind == "delete_product" else ctx.slug,
            "title": i18n.message(f"chat.action.{kind}"),
            "lines": lines,
            "reason": " ".join(str(args.get("reason") or "").split())[:300],
            "state": "open",
            "result": None,
            "proposed_at": int(time.time()),
        })


def decide(action_id: str, confirm: bool) -> dict:
    """The user's click. Runs once: a second click on a card that is no longer open
    changes nothing."""
    from . import conversation
    chat = conversation()
    with chat.lock:
        entry = chat.find_action(action_id)
        if entry is None:
            raise ActionError("Unknown action.")
        if entry.get("state") != "open":
            return entry
        chat.update_action(entry, state="running" if confirm else "cancelled",
                           decided_at=int(time.time()))
    if not confirm:
        chat.note_for_brain(i18n.t("chat.notice.cancelled", "de",
                                   action=i18n.t(f"chat.action.{entry['action']}", "de")))
        return entry
    try:
        result = _execute(entry)
        chat.update_action(entry, state="done", result=result)
        outcome = i18n.render(result, "de")
    except Exception as error:  # noqa: BLE001 - the card says what went wrong
        traceback.print_exc()
        chat.update_action(entry, state="failed",
                           result=i18n.message("chat.action.failed", error=f"{error}"))
        outcome = f"fehlgeschlagen: {error}"
    chat.note_for_brain(i18n.t("chat.notice.confirmed", "de",
                               action=i18n.t(f"chat.action.{entry['action']}", "de"),
                               outcome=outcome))
    return entry


def _execute(entry: dict) -> dict:
    from .. import server
    kind = entry["action"]
    params = entry.get("params") or {}
    slug = entry.get("product") or ""
    config = core.load_config()
    product = products.get(config, slug) if slug else None
    if kind not in ("change_safety", "delete_synced_data") and not product:
        raise ActionError(i18n.t("error.product_not_found"))

    if kind == "publish_to_owned_channels":
        results = server.publish_owned(config, product, slug,
                                       {"title": params.get("title", ""),
                                        "body": params.get("body", ""), "angle": "chat"})
        good = [r["channel"] for r in results if r.get("ok")]
        bad = [r["channel"] for r in results if not r.get("ok")]
        return i18n.message("chat.action.result.published", ok=len(good), total=len(results),
                            failed=", ".join(bad) or "-")
    if kind == "mark_posted":
        community_id = params["community_id"]
        item = _queue_item(slug, community_id) or {}
        entry_data = _community(slug, community_id) or {
            "id": community_id, "name": item.get("community") or community_id,
            "platform": item.get("platform") or "forum"}
        server.mark_posted(slug, entry_data, item)
        return i18n.message("chat.action.result.marked", community=entry_data.get("name", ""))
    if kind == "remove_from_campaign":
        queue = core.load_product(slug, "queue", [])
        kept = [item for item in queue if item.get("community_id") != params["community_id"]]
        if len(kept) == len(queue):
            raise ActionError("No longer in the campaign.")
        core.save_product(slug, "queue", kept)
        return i18n.message("chat.action.result.removed")
    if kind == "replace_campaign":
        if params.get("mode") == "full_run":
            if not server._start_job("run"):
                raise ActionError(i18n.t("scan.busy"))
            threading.Thread(target=server._run_everything, args=(slug, False, PLATFORMS),
                             daemon=True).start()
            return i18n.message("chat.action.result.run_started")
        queue = server.prepare_queue(
            config, product, slug,
            verdicts=[rules.OPEN] if params.get("green_only") else [rules.OPEN, rules.CONDITIONAL],
            limit=params.get("limit") or 25, use_api=False)
        return i18n.message("chat.action.result.prepared", count=len(queue))
    if kind == "delete_product":
        if not products.remove(config, slug):
            raise ActionError(i18n.t("error.product_not_found"))
        core.save_config(config)
        core.forget_product(slug)
        return i18n.message("chat.action.result.deleted")
    if kind == "change_safety":
        config.setdefault("safety", {}).update(params)
        core.save_config(config)
        return i18n.message("chat.action.result.safety")
    if kind == "delete_synced_data":
        with server._job_lock:
            busy = server.JOB["running"]
        if busy:
            raise ActionError(i18n.t("scan.busy"))
        account.delete_synced(config)
        return i18n.message("chat.action.result.synced_deleted")
    raise ActionError("Unknown action.")
