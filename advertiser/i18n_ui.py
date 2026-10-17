"""
Translation catalogue, interface shell: navigation, overview, dialogs and the
messages added with the 0.4 interface.

Same dictionary as i18n.py - kept in its own file so the long-form catalogue there
stays readable. Entries here override entries of the same name there.
"""

from __future__ import annotations

EN_UI: dict[str, str] = {
    # -- Navigation ----------------------------------------------------------
    "tab.overview": "Overview",
    "tab.legal": "Imprint & privacy",
    "page.legal.sub": "Who is behind the app, and what it does with data",
    "legal.imprint": "Imprint",
    "legal.privacy": "Privacy notice",
    "account.privacy_link": "Privacy notice",
    "nav.group.plan": "Plan",
    "nav.group.reach": "Reach",
    "nav.group.publish": "Publish",
    "nav.group.help": "Help & settings",
    "page.overview.sub": "Where this product stands, and what to do next",
    "page.product.sub": "Everything the tool does comes out of this profile",
    "page.analysis.sub": "What the product page says about the product",
    "page.strategy.sub": "Which channels are worth it - and which are not, and why",
    "page.assets.sub": "Finished copy, within each channel's character limits",
    "page.seeds.sub": "Where the scan starts looking",
    "page.communities.sub": "Found communities, their rules, and a verdict on each",
    "page.campaign.sub": "Prepared posts, spread over days - you send them",
    "page.channels.sub": "Your own channels - the only place the app posts by itself",
    "page.history.sub": "Everything that went out",
    "page.manual.sub": "The whole tool, explained",
    "page.settings.sub": "Keys, limits and language",
    "platform.forum": "Forum",
    "field.links.repo": "Links -> Repository",

    # -- Common --------------------------------------------------------------
    "action.confirm": "Confirm",
    "action.delete": "Delete",
    "common.all": "All",
    "common.today": "Today",
    "common.tomorrow": "Tomorrow",
    "common.unsaved": "Unsaved changes",
    "common.unsaved_title": "Discard unsaved changes?",
    "common.unsaved_body": "The product profile has changes that were not saved.",
    "common.discard": "Discard",

    # -- Overview ------------------------------------------------------------
    "overview.welcome_title": "Welcome to Mutexx Advertiser",
    "overview.welcome_body": "Describe your product. The tool reads its page, picks the "
                             "channels that suit it, finds communities whose rules allow it "
                             "and writes a post for each. It publishes nothing in other "
                             "people's communities - the last click stays yours.",
    "overview.welcome_step1": "Describe your product: a name, its page, one sentence.",
    "overview.welcome_step2": "Press Run everything - analysis, strategy, scan and copy in "
                              "one pass.",
    "overview.welcome_step3": "Work through the campaign. Every post is ready; you send it.",
    "overview.create_title": "Your first product",
    "overview.create": "Create product",
    "overview.name_ph": "Product name",
    "overview.no_one_liner": "No one-liner yet - add one in the product profile.",
    "overview.budget": "{amount} EUR budget per month",
    "overview.no_budget": "No budget - organic only",
    "overview.next": "Next step",
    "overview.kpi.communities": "Communities",
    "overview.kpi.green": "{count} with no promotion ban",
    "overview.kpi.queue": "Prepared posts",
    "overview.kpi.queue_today": "{count} due today",
    "overview.kpi.posted": "Posted",
    "overview.kpi.posted_week": "{count} in the last 7 days",
    "overview.kpi.assets": "Assets",
    "overview.kpi.assets_of": "of {total} available",
    "overview.safety_title": "The last click stays with you",
    "overview.safety_body": "Fully automatic only in your own channels. In other people's "
                            "communities the app prepares everything and you send it - that "
                            "is what keeps a campaign from ending in a banned domain.",
    "overview.safety_today": "Manual posts in the last 24 hours: {count} of {limit}",
    "overview.last_run": "Last run",
    "overview.no_run_yet": "No full run in this session yet. Run everything walks analysis, "
                           "strategy, seed lists, scan, copy and campaign in one pass.",
    "step.product.done": "complete",
    "step.product.todo": "URL or one-liner missing",
    "step.analysis.done": "{count} keywords",
    "step.strategy.done": "{count} channels",
    "step.assets.done": "{count} written",
    "step.seeds.done": "{count} entries",
    "step.seeds.todo": "optional",
    "step.communities.done": "{count} found",
    "step.campaign.done": "{count} prepared",
    "step.todo": "not yet",
    "next.product": "Complete the product profile - the URL and the one-liner are what "
                    "everything else is built from.",
    "next.run": "Everything is in place for a first run. It takes a few minutes and "
                "publishes nothing.",
    "next.campaign": "Communities are rated. Prepare the campaign to get a draft for every "
                     "suitable one.",
    "next.post": "{count} prepared posts are due. Start posting mode and work through them.",
    "next.seeds": "Add forums to the seed lists - without them the scan covers Lemmy, "
                  "Hacker News and Lobsters only (and Reddit, once approved).",
    "next.done": "Nothing due right now. The next post is scheduled for {date}.",
    "next.rescan": "The campaign is through. Scan again in a few weeks - communities and "
                   "their rules change.",
    "next.go": "Go there",

    # -- Product -------------------------------------------------------------
    "product.section.identity": "Identity",
    "product.section.market": "Market and budget",
    "product.section.market_sub": "Who it is for and what it costs - this decides which "
                                  "channels the strategy even considers.",
    "product.section.text": "Description and keywords",
    "product.section.links": "Links",
    "product.saved": "Profile saved.",
    "product.deleted": "Product deleted.",

    # -- Analysis / strategy / assets ----------------------------------------
    "analysis.empty_title": "No analysis yet",
    "analysis.words_label": "words on the page",
    "strategy.empty_title": "No strategy yet",
    "strategy.phases": "Phases",
    "strategy.built": "Strategy rebuilt.",
    "assets.build_all": "Generate all recommended",
    "assets.all_done": "{count} assets generated.",
    "assets.ready": "ready",

    # -- Seeds ---------------------------------------------------------------
    "seeds.saved": "Seed lists saved.",

    # -- Communities ---------------------------------------------------------
    "communities.empty_title": "No communities yet",
    "communities.no_match": "Nothing matches this filter.",
    "communities.pick": "Pick a community on the left to see its rules, the verdict and a "
                        "ready draft.",
    "communities.add_hint": "Paste the community's rules - the verdict is computed from them "
                            "exactly as for scanned ones.",
    "communities.members_short": "members",
    "communities.per_day": "posts per day",
    "communities.score": "score",
    "communities.draft_hint": "Choose an angle and generate a draft.",
    "communities.pasted_rules": "Pasted rules",

    # -- Campaign ------------------------------------------------------------
    "campaign.title": "Campaign",
    "campaign.mode_hint": "Prepare drafts for every suitable community, spread over days by "
                          "the safety catch. Posting mode then walks you through them one at "
                          "a time: copy, open the form, send, next.",
    "campaign.empty_title": "No campaign yet",
    "campaign.group_count": "{count} posts",
    "campaign.counter": "Post {current} of {total}",
    "campaign.post_this": "Post this one",

    # -- Owned channels ------------------------------------------------------
    "channels.masked_note": "A webhook URL is a password: whoever has it can post as your "
                            "server. The interface only ever shows it masked.",
    "channels.mastodon_sub": "Your own account. Create a token under Preferences -> "
                             "Development with the write:statuses scope.",
    "channels.test_title": "Publish to your own channels",
    "channels.test_sub": "Sends the current draft - or, without one, a short product "
                         "announcement - to every channel above. This is real and public.",
    "channels.test_confirm_title": "Publish a real post?",
    "channels.test_confirm": "This publishes a public post to {count} owned channel(s) "
                             "right now: {channels}.",
    "channels.publish_now": "Publish now",
    "channels.hook_added": "Webhook added.",
    "channels.remove_hook": "Remove this webhook?",
    "channels.saved": "Mastodon saved.",
    "channels.mastodon_missing": "Mastodon is not configured.",

    # -- History -------------------------------------------------------------
    "history.count": "{count} entries",
    "history.empty_body": "Posts you mark as sent, and everything the owned channels "
                          "publish, are recorded here - the safety catch counts against it.",
    "history.result.posted": "posted by hand",
    "history.result.sent": "sent automatically",
    "history.result.failed": "failed (HTTP {status})",

    # -- Manual / settings ---------------------------------------------------
    "manual.contents": "Contents",
    "settings.data": "Data and privacy",
    "settings.data_dir": "Data folder",
    "settings.data_note": "Configuration, keys and campaign data live in this folder, on this "
                          "computer only. Nothing is sent anywhere except to the services you "
                          "use. No account, no telemetry.",
    "settings.model_hint": "Default and recommended: claude-opus-5-5.",
    "settings.safety_sub": "Holds the pace of posts into other people's communities. Several "
                           "on one day is exactly the pattern that reads as spam.",
    "settings.max_per_day": "Max. manual posts per day (Reddit, Lemmy, Hacker News and "
                            "Lobsters together)",
    "settings.secret_stored": "stored - type to replace",
    "settings.secret_remove": "Remove",
    "settings.secret_remove_title": "Remove this stored key?",
    "settings.secret_removed": "Removed.",
    "settings.saved": "Settings saved.",
    "settings.reddit_hint": "Reddit's API needs <b>explicit approval</b> before any access - "
                            "request it through Reddit's developer form first. Once approved: "
                            "on reddit.com/prefs/apps create an app of type <b>script</b>, "
                            "redirect uri <b>http://localhost:8777</b>. The client ID is printed "
                            "small <i>underneath</i> the app name. Read-only. Without approval "
                            "everything else works, and subreddits can be added by hand.",

    # -- Guard (wording widened: the limit covers every manual network) -------
    "guard.daily_limit": "Daily limit reached: {count} manual posts already went out in the "
                         "last 24 hours (limit {limit}). Several communities on one day is "
                         "exactly the pattern that reads as spam.",

    # -- Scan progress -------------------------------------------------------
    "scan.step.reddit_search": "Reddit search: {keyword}",
    "scan.step.reddit_candidates": "{count} subreddit candidates found - loading their details",
    "scan.step.reddit_about": "Details for r/{name}",
    "scan.step.reddit_neighbour": "Neighbouring subreddit r/{name}",
    "scan.step.rules": "Rules and activity: {name}",
    "scan.step.forum": "Checking forum: {name}",
    "scan.step.forum_new": "Checking a newly found forum: {name}",
    "scan.step.lemmy_search": "Lemmy search on {host}: {keyword}",
    "scan.step.hackernews": "Hacker News: rules and the topic's record",
    "scan.step.lobsters": "Lobsters: rules and matching tags",

    # -- Backup --------------------------------------------------------------
    "backup.title": "Backup",
    "backup.hint": "All products with their analyses, campaigns and history in one file - "
                   "without any key or password. Restoring adds missing products and replaces "
                   "ones with the same name; nothing else is touched.",
    "backup.export": "Save backup",
    "backup.import": "Restore backup",
    "backup.not_a_backup": "This is not a Mutexx Advertiser backup file.",
    "backup.too_new": "This backup comes from a newer version ({version}). Update the app first.",
    "backup.bad_product": "The backup contains a product with an invalid name and was not used.",
    "backup.restore_title": "Restore this backup?",
    "backup.restore_body": "{count} product(s): {names}. Saved {when} with version {version}. "
                           "Products of the same name here are replaced by the ones in the file.",
    "backup.restore_confirm": "Restore",
    "backup.restored": "Restored: {added} added, {replaced} replaced. Keys are not part of a "
                       "backup - enter them again under Settings if needed.",

    # -- Account: delete -----------------------------------------------------
    "account.delete_data": "Delete synced data",
    "account.delete_title": "Delete everything this app stored in your account?",
    "account.delete_body": "Removes the products, campaigns and history this app synced to your "
                           "Mutexx account, and signs you out. The data on this computer stays. "
                           "Other Mutexx apps and the account itself are not affected.",
    "account.delete_confirm": "Delete from the account",
    "account.deleted": "{count} records removed from your account. You are signed out; the data "
                       "on this computer is unchanged.",

    # -- Campaign export -----------------------------------------------------
    "campaign.export_md": "Markdown",
    "campaign.export_csv": "CSV",
    "campaign.export_note": "Prepared by Mutexx Advertiser. Read every community's rules once "
                            "more before you post, and keep to the dates - several posts on one "
                            "day is the pattern that reads as spam.",
    "campaign.export_verdict": "Rules",
    "campaign.export_where": "Where",

    # -- Updates (desktop app) -----------------------------------------------
    "update.title": "Update {version} available",
    "update.installed": "Installed: {version}",
    "update.admin_note": "Windows asks once for administrator rights - the app lives under "
                         "Program Files. Your data is not touched.",
    "update.install": "Install now",
    "update.retry": "Try again",
    "update.later": "Later",
    "update.downloading": "{done} of {total} MB - {percent} %",
    "update.downloading_unknown": "{done} MB downloaded",
    "update.installing": "Installing - the app restarts on its own in a moment.",
    "update.failed": "The update failed: {error}",
    "update.tag": "Update {version}",
    "update.check": "Check for updates",
    "update.checking": "Checking ...",
    "update.up_to_date": "You are on the latest version ({version}).",
    "update.check_failed": "Could not check for updates: {error}",
    "settings.version": "Version",

    # -- The chat route (Claude, ChatGPT, Gemini with your own subscription) ---
    "claudeai.button": "via chat",
    "claudeai.analyse": "Analyse via chat",
    "claudeai.strategy": "Summary via chat",
    "claudeai.seeds": "Suggestions via chat",
    "claudeai.title.draft": "Write this post in your AI chat",
    "claudeai.title.asset": "Write this copy in your AI chat",
    "claudeai.title.analysis": "Analyse the product in your AI chat",
    "claudeai.title.strategy": "Summarise the strategy in your AI chat",
    "claudeai.title.seeds": "Suggest starting points in your AI chat",
    "claudeai.intro": "Uses your own subscription - Claude, ChatGPT or Gemini - instead of an "
                      "API key. None of them lets other apps use a subscription on your behalf, "
                      "so the request goes to the chat and you send it there yourself. Then copy "
                      "the whole answer back here; it is checked exactly like an API answer.",
    "claudeai.pick": "Where to",
    "claudeai.service.claudeai": "Claude (web)",
    "claudeai.service.claudeapp": "Claude app",
    "claudeai.service.chatgpt": "ChatGPT",
    "claudeai.service.gemini": "Gemini",
    "claudeai.copy_open": "Open {service} with the request",
    "claudeai.copy_open_paste": "Copy the request and open {service}",
    "claudeai.copied": "Opened with the request filled in - send it there. It is on your "
                       "clipboard too.",
    "claudeai.copied_paste": "Copied. Paste it into the chat (Ctrl+V) and send it.",
    "claudeai.show": "Show the request ({count} characters)",
    "claudeai.step2": "Paste the whole answer - the app finds the JSON itself.",
    "claudeai.answer_ph": "The answer from the chat ...",
    "claudeai.apply": "Use the answer",
    "claudeai.applied": "The answer was used.",
    "claudeai.nothing_to_ask": "There is nothing to ask the AI here.",
    "assets.source.claudeai": "Claude chat",
    "assets.source.chat_claudeai": "Claude chat",
    "assets.source.chat_chatgpt": "ChatGPT chat",
    "assets.source.chat_gemini": "Gemini chat",
    "assets.source.gemini": "Gemini API",
    "assets.source.anthropic": "Claude API",
    "assets.source.openai": "OpenAI API",
    "overview.use_ai": "use AI (key on file)",
    "overview.no_ai": "Without an AI key the run works from templates. For AI copy, add a key "
                      "for Claude, OpenAI or Gemini under Settings - or use your own "
                      "subscription: the 'via chat' buttons on Analysis, Strategy, Assets and "
                      "every draft.",
    "settings.anthropic": "AI provider (optional)",
    "settings.anthropic_hint": "Without a key the app works from templates. With a key - Claude, "
                               "OpenAI or Google Gemini - analysis, strategy summaries, drafts "
                               "and ad copy are written freely. Gemini keys from Google AI Studio "
                               "come with a free allowance. No key but a subscription? The 'via "
                               "chat' buttons take each request to Claude, ChatGPT or Gemini.",
    "settings.provider": "Provider",
    "settings.ai_test": "Test",
    "settings.ai_ok": "{provider} answers ({model}).",
    "settings.get_key": "Get a key",
    "error.no_api_key": "No AI key on file. Add one under Settings - or use 'via chat'.",
    "error.ai_status": "{provider} answered with {status}: {detail}",
    "seeds.needs_key": "That needs an AI key in Settings - or use 'Suggestions via chat'.",
    "run.skipped.seeds_no_key": "No seed suggestion: that needs an AI key. Enter subreddits and "
                                "forums under Seed lists yourself, or use 'Suggestions via chat'.",
    "analysis.step.api": "Free analysis via the AI",

    # -- Mutexx account ------------------------------------------------------
    "account.title": "Mutexx account",
    "account.optional": "optional",
    "account.local_only": "not signed in - everything stays local",
    "account.pitch": "One account for all Mutexx apps. Signed in, your products and "
                     "campaigns sync between your computers - including the history the "
                     "safety catch counts against, so a second machine never proposes a "
                     "community you posted to yesterday.",
    "account.never_synced": "Never synced: API keys, the Reddit secret, the Mastodon token "
                            "and Discord webhooks. They stay on this computer.",
    "account.display_name": "Display name",
    "account.email": "E-mail",
    "account.password": "Password",
    "account.sign_in": "Sign in",
    "account.create": "Create account",
    "account.no_account": "No account yet? Create one",
    "account.have_one": "Already have one? Sign in",
    "account.welcome": "Signed in. Syncing ...",
    "account.check_inbox": "Almost there - confirm the e-mail sent to {email}, then sign in.",
    "account.connected": "connected",
    "account.what_syncs": "Product profiles, seed lists, analysis, strategy, assets, "
                          "communities, campaign and history sync in the background every "
                          "few minutes. Keys and passwords never leave this computer.",
    "account.signed_in_as": "signed in as",
    "account.this_device": "this device",
    "account.sync_now": "Sync now",
    "account.syncing": "syncing ...",
    "account.synced_short": "sync on",
    "account.never": "Not synced yet.",
    "account.last_ok": "Last sync {when}: {pulled} received, {pushed} sent.",
    "account.conflicts": "{count} edited on two devices at once - the other device's "
                         "version was kept, yours is saved under data/account/conflicts.",
    "account.last_offline": "Last attempt {when}: no connection. Changes stay here and go "
                            "out with the next sync.",
    "account.last_error": "Last attempt {when} failed: {error}",
    "account.sign_out": "Sign out",
    "account.sign_out_title": "Sign out of the Mutexx account?",
    "account.sign_out_body": "Your data stays on this computer. It just stops syncing.",
    "account.signed_out": "Signed out.",
    "account.missing_fields": "E-mail and password, please.",
    "account.password_short": "The password needs at least 8 characters.",
    "account.wrong_credentials": "E-mail or password is not right.",
    "account.not_confirmed": "This account's e-mail address is not confirmed yet - look for "
                             "the confirmation e-mail.",
    "account.signup_failed": "The account could not be created: {error}",
    "account.not_signed_in": "Not signed in.",
    "account.expired": "The session has expired - please sign in again.",
    "account.unauthorized": "The account server refused the request - please sign in again.",
    "account.offline": "No connection to the account server ({error}).",
    "account.failed": "Sync failed: {error}",

    # -- Errors --------------------------------------------------------------
    "error.network": "No connection to the app. Is the window with the server still open?",
    "error.forbidden_origin": "Refused: the request did not come from this app's own page.",
    "error.webhook_url": "A webhook URL starts with https://",
    "error.api_refused": "The model declined this request.",
    "error.api_truncated": "The model's answer was cut off before the JSON was complete.",

    # -- Reddit --------------------------------------------------------------
    "reddit.no_credentials": "No Reddit API access on file. Reddit answers requests without "
                             "an approved, registered app with 403. Request access, create an "
                             "app of type 'script' at reddit.com/prefs/apps and put the client "
                             "ID and secret into Settings.",
    "reddit.no_token": "Reddit issued no token. Details: {details}",
    "reddit.no_token_need_bot": "Reddit issued no token. For script apps Reddit now usually "
                                "requires a separate bot account: create one, add it as a "
                                "developer of the app under prefs/apps and enter it here under "
                                "'Bot account'. Details: {details}",
    "reddit.no_token_check": "Reddit issued no token. Check the client ID (the small print "
                             "UNDER the app name), the secret, and whether the bot account is "
                             "listed as a developer of the app. With two-factor sign-in the "
                             "password goes in as 'password:2facode'. Details: {details}",
    "reddit.no_read_access": "Token received, but no read access. Check that the app type is "
                             "'script'.",
    "reddit.connected": "Connected to the Reddit API (method: {mode}).",
}


DE_UI: dict[str, str] = {
    "tab.overview": "Übersicht",
    "tab.legal": "Impressum & Datenschutz",
    "page.legal.sub": "Wer hinter der App steht, und was sie mit Daten macht",
    "legal.imprint": "Impressum",
    "legal.privacy": "Datenschutzhinweise",
    "account.privacy_link": "Datenschutzhinweise",
    "nav.group.plan": "Planen",
    "nav.group.reach": "Reichweite",
    "nav.group.publish": "Veröffentlichen",
    "nav.group.help": "Hilfe & Einstellungen",
    "page.overview.sub": "Wo dieses Produkt steht - und was als Nächstes zu tun ist",
    "page.product.sub": "Alles, was das Werkzeug tut, kommt aus diesem Profil",
    "page.analysis.sub": "Was die Produktseite über das Produkt sagt",
    "page.strategy.sub": "Welche Kanäle sich lohnen - welche nicht, und warum",
    "page.assets.sub": "Fertige Texte, innerhalb der Zeichengrenzen jedes Kanals",
    "page.seeds.sub": "Wo der Scan zu suchen beginnt",
    "page.communities.sub": "Gefundene Communities, ihre Regeln und ein Urteil zu jeder",
    "page.campaign.sub": "Vorbereitete Beiträge, über Tage verteilt - abschicken tust du",
    "page.channels.sub": "Deine eigenen Kanäle - der einzige Ort, an dem die App selbst postet",
    "page.history.sub": "Alles, was rausging",
    "page.manual.sub": "Das ganze Werkzeug, erklärt",
    "page.settings.sub": "Schlüssel, Grenzen und Sprache",
    "platform.forum": "Forum",
    "field.links.repo": "Links -> Repository",

    "action.confirm": "Bestätigen",
    "action.delete": "Löschen",
    "common.all": "Alle",
    "common.today": "Heute",
    "common.tomorrow": "Morgen",
    "common.unsaved": "Ungespeicherte Änderungen",
    "common.unsaved_title": "Ungespeicherte Änderungen verwerfen?",
    "common.unsaved_body": "Das Produktprofil hat Änderungen, die nicht gespeichert wurden.",
    "common.discard": "Verwerfen",

    "overview.welcome_title": "Willkommen beim Mutexx Advertiser",
    "overview.welcome_body": "Beschreibe dein Produkt. Das Werkzeug liest seine Seite, wählt "
                             "die Kanäle, die dazu passen, findet Communities, deren Regeln es "
                             "erlauben, und schreibt für jede einen Beitrag. In fremden "
                             "Communities veröffentlicht es nichts - der letzte Klick bleibt "
                             "bei dir.",
    "overview.welcome_step1": "Beschreibe dein Produkt: Name, Seite, ein Satz.",
    "overview.welcome_step2": "Drücke „Alles durchlaufen lassen“ - Analyse, Strategie, Scan "
                              "und Texte in einem Durchgang.",
    "overview.welcome_step3": "Arbeite die Kampagne ab. Jeder Beitrag ist fertig; abschicken "
                              "tust du.",
    "overview.create_title": "Dein erstes Produkt",
    "overview.create": "Produkt anlegen",
    "overview.name_ph": "Produktname",
    "overview.no_one_liner": "Noch kein Einzeiler - im Produktprofil ergänzen.",
    "overview.budget": "{amount} EUR Budget im Monat",
    "overview.no_budget": "Kein Budget - nur organisch",
    "overview.next": "Nächster Schritt",
    "overview.kpi.communities": "Communities",
    "overview.kpi.green": "{count} ohne Werbeverbot",
    "overview.kpi.queue": "Vorbereitete Beiträge",
    "overview.kpi.queue_today": "{count} heute fällig",
    "overview.kpi.posted": "Gepostet",
    "overview.kpi.posted_week": "{count} in den letzten 7 Tagen",
    "overview.kpi.assets": "Werbemittel",
    "overview.kpi.assets_of": "von {total} möglichen",
    "overview.safety_title": "Der letzte Klick bleibt bei dir",
    "overview.safety_body": "Vollautomatisch nur in deinen eigenen Kanälen. In fremden "
                            "Communities bereitet die App alles vor und du schickst es ab - "
                            "genau das bewahrt eine Kampagne davor, in einer gesperrten Domain "
                            "zu enden.",
    "overview.safety_today": "Manuelle Beiträge in den letzten 24 Stunden: {count} von {limit}",
    "overview.last_run": "Letzter Durchlauf",
    "overview.no_run_yet": "In dieser Sitzung noch kein kompletter Durchlauf. „Alles "
                           "durchlaufen lassen“ geht Analyse, Strategie, Startlisten, Scan, "
                           "Texte und Kampagne in einem Durchgang ab.",
    "step.product.done": "vollständig",
    "step.product.todo": "URL oder Einzeiler fehlt",
    "step.analysis.done": "{count} Stichwörter",
    "step.strategy.done": "{count} Kanäle",
    "step.assets.done": "{count} geschrieben",
    "step.seeds.done": "{count} Einträge",
    "step.seeds.todo": "optional",
    "step.communities.done": "{count} gefunden",
    "step.campaign.done": "{count} vorbereitet",
    "step.todo": "noch nicht",
    "next.product": "Produktprofil vervollständigen - URL und Einzeiler sind das, worauf alles "
                    "andere aufbaut.",
    "next.run": "Alles bereit für einen ersten Durchlauf. Er dauert ein paar Minuten und "
                "veröffentlicht nichts.",
    "next.campaign": "Die Communities sind bewertet. Bereite die Kampagne vor, um für jede "
                     "geeignete einen Entwurf zu bekommen.",
    "next.post": "{count} vorbereitete Beiträge sind fällig. Starte den Posting-Modus und "
                 "arbeite sie ab.",
    "next.seeds": "Trag Foren in die Startlisten ein - ohne sie deckt der Scan nur Lemmy, "
                  "Hacker News und Lobsters ab (und Reddit, sobald freigegeben).",
    "next.done": "Gerade ist nichts fällig. Der nächste Beitrag ist für {date} geplant.",
    "next.rescan": "Die Kampagne ist durch. In ein paar Wochen erneut scannen - Communities "
                   "und ihre Regeln ändern sich.",
    "next.go": "Hingehen",

    "product.section.identity": "Identität",
    "product.section.market": "Markt und Budget",
    "product.section.market_sub": "Für wen es ist und was es kostet - das entscheidet, welche "
                                  "Kanäle die Strategie überhaupt in Betracht zieht.",
    "product.section.text": "Beschreibung und Stichwörter",
    "product.section.links": "Links",
    "product.saved": "Profil gespeichert.",
    "product.deleted": "Produkt gelöscht.",

    "analysis.empty_title": "Noch keine Analyse",
    "analysis.words_label": "Wörter auf der Seite",
    "strategy.empty_title": "Noch keine Strategie",
    "strategy.phases": "Phasen",
    "strategy.built": "Strategie neu erstellt.",
    "assets.build_all": "Alle empfohlenen erzeugen",
    "assets.all_done": "{count} Werbemittel erzeugt.",
    "assets.ready": "fertig",

    "seeds.saved": "Startlisten gespeichert.",

    "communities.empty_title": "Noch keine Communities",
    "communities.no_match": "Nichts passt zu diesem Filter.",
    "communities.pick": "Wähle links eine Community, um ihre Regeln, das Urteil und einen "
                        "fertigen Entwurf zu sehen.",
    "communities.add_hint": "Füge die Regeln der Community ein - das Urteil wird daraus genauso "
                            "berechnet wie bei gescannten.",
    "communities.members_short": "Mitglieder",
    "communities.per_day": "Beiträge pro Tag",
    "communities.score": "Punkte",
    "communities.draft_hint": "Blickwinkel wählen und einen Entwurf erzeugen.",
    "communities.pasted_rules": "Eingefügte Regeln",

    "campaign.title": "Kampagne",
    "campaign.mode_hint": "Entwürfe für jede geeignete Community vorbereiten, vom "
                          "Schutzschalter über Tage verteilt. Der Posting-Modus führt dann "
                          "einzeln durch: kopieren, Formular öffnen, abschicken, weiter.",
    "campaign.empty_title": "Noch keine Kampagne",
    "campaign.group_count": "{count} Beiträge",
    "campaign.counter": "Beitrag {current} von {total}",
    "campaign.post_this": "Diesen posten",

    "channels.masked_note": "Eine Webhook-URL ist ein Passwort: Wer sie hat, kann als dein "
                            "Server posten. Die Oberfläche zeigt sie nur maskiert.",
    "channels.mastodon_sub": "Dein eigenes Konto. Token unter Einstellungen -> Entwicklung "
                             "mit dem Recht write:statuses anlegen.",
    "channels.test_title": "In eigene Kanäle veröffentlichen",
    "channels.test_sub": "Schickt den aktuellen Entwurf - oder ohne einen eine kurze "
                         "Produktankündigung - an jeden Kanal oben. Das ist echt und "
                         "öffentlich.",
    "channels.test_confirm_title": "Echten Beitrag veröffentlichen?",
    "channels.test_confirm": "Das veröffentlicht jetzt einen öffentlichen Beitrag in "
                             "{count} eigene(n) Kanal/Kanäle: {channels}.",
    "channels.publish_now": "Jetzt veröffentlichen",
    "channels.hook_added": "Webhook hinzugefügt.",
    "channels.remove_hook": "Diesen Webhook entfernen?",
    "channels.saved": "Mastodon gespeichert.",
    "channels.mastodon_missing": "Mastodon ist nicht eingerichtet.",

    "history.count": "{count} Einträge",
    "history.empty_body": "Beiträge, die du als gesendet markierst, und alles, was die eigenen "
                          "Kanäle veröffentlichen, landen hier - der Schutzschalter zählt "
                          "dagegen.",
    "history.result.posted": "von Hand gepostet",
    "history.result.sent": "automatisch gesendet",
    "history.result.failed": "fehlgeschlagen (HTTP {status})",

    "manual.contents": "Inhalt",
    "settings.data": "Daten und Datenschutz",
    "settings.data_dir": "Datenordner",
    "settings.data_note": "Konfiguration, Schlüssel und Kampagnendaten liegen in diesem Ordner, "
                          "nur auf diesem Rechner. Nichts geht irgendwohin außer an die Dienste, "
                          "die du nutzt. Kein Konto, keine Telemetrie.",
    "settings.model_hint": "Voreinstellung und Empfehlung: claude-opus-5-5.",
    "settings.safety_sub": "Hält das Tempo der Beiträge in fremden Communities. Mehrere an einem "
                           "Tag sind genau das Muster, das als Spam gelesen wird.",
    "settings.max_per_day": "Max. manuelle Beiträge pro Tag (Reddit, Lemmy, Hacker News und "
                            "Lobsters zusammen)",
    "settings.secret_stored": "hinterlegt - zum Ersetzen neu eingeben",
    "settings.secret_remove": "Entfernen",
    "settings.secret_remove_title": "Diesen hinterlegten Schlüssel entfernen?",
    "settings.secret_removed": "Entfernt.",
    "settings.saved": "Einstellungen gespeichert.",
    "settings.reddit_hint": "Reddits API verlangt vor jedem Zugriff eine <b>ausdrückliche "
                            "Freigabe</b> - zuerst über Reddits Entwicklerformular beantragen. "
                            "Nach der Freigabe: auf reddit.com/prefs/apps eine App vom Typ "
                            "<b>script</b> anlegen, redirect uri <b>http://localhost:8777</b>. "
                            "Die Client-ID steht klein <i>unter</i> dem App-Namen. Nur "
                            "Lesezugriff. Ohne Freigabe funktioniert alles andere, und "
                            "Subreddits lassen sich von Hand aufnehmen.",

    "guard.daily_limit": "Tageslimit erreicht: in den letzten 24 Stunden gingen bereits {count} "
                         "manuelle Beiträge raus (Limit {limit}). Mehrere Communities am selben "
                         "Tag sind genau das Muster, das als Spam erkannt wird.",

    "scan.step.reddit_search": "Reddit-Suche: {keyword}",
    "scan.step.reddit_candidates": "{count} Subreddit-Kandidaten gefunden - lade Stammdaten",
    "scan.step.reddit_about": "Stammdaten r/{name}",
    "scan.step.reddit_neighbour": "Nachbar-Subreddit r/{name}",
    "scan.step.rules": "Regeln und Aktivität: {name}",
    "scan.step.forum": "Forum prüfen: {name}",
    "scan.step.forum_new": "Neu gefundenes Forum prüfen: {name}",
    "scan.step.lemmy_search": "Lemmy-Suche auf {host}: {keyword}",
    "scan.step.hackernews": "Hacker News: Regeln und Themenlage",
    "scan.step.lobsters": "Lobsters: Regeln und passende Tags",

    "backup.title": "Datensicherung",
    "backup.hint": "Alle Produkte mit Analysen, Kampagnen und Verlauf in einer Datei - ohne "
                   "Schlüssel oder Passwörter. Beim Wiederherstellen kommen fehlende Produkte "
                   "dazu, gleichnamige werden ersetzt; sonst wird nichts angefasst.",
    "backup.export": "Sicherung speichern",
    "backup.import": "Sicherung wiederherstellen",
    "backup.not_a_backup": "Das ist keine Sicherungsdatei des Mutexx Advertiser.",
    "backup.too_new": "Diese Sicherung stammt aus einer neueren Version ({version}). Bitte "
                      "zuerst die App aktualisieren.",
    "backup.bad_product": "Die Sicherung enthält ein Produkt mit ungültigem Namen und wurde "
                          "nicht verwendet.",
    "backup.restore_title": "Diese Sicherung wiederherstellen?",
    "backup.restore_body": "{count} Produkt(e): {names}. Gespeichert {when} mit Version {version}. "
                           "Gleichnamige Produkte hier werden durch die aus der Datei ersetzt.",
    "backup.restore_confirm": "Wiederherstellen",
    "backup.restored": "Wiederhergestellt: {added} neu, {replaced} ersetzt. Schlüssel sind nicht "
                       "Teil einer Sicherung - bei Bedarf unter Einstellungen neu eintragen.",
    "account.delete_data": "Abgeglichene Daten löschen",
    "account.delete_title": "Alles löschen, was diese App in deinem Konto gespeichert hat?",
    "account.delete_body": "Entfernt die Produkte, Kampagnen und den Verlauf, die diese App in "
                           "dein Mutexx Konto abgeglichen hat, und meldet dich ab. Die Daten auf "
                           "diesem Rechner bleiben. Andere Mutexx-Apps und das Konto selbst "
                           "bleiben unberührt.",
    "account.delete_confirm": "Aus dem Konto löschen",
    "account.deleted": "{count} Einträge aus deinem Konto entfernt. Du bist abgemeldet; die "
                       "Daten auf diesem Rechner sind unverändert.",
    "campaign.export_md": "Markdown",
    "campaign.export_csv": "CSV",
    "campaign.export_note": "Vorbereitet mit dem Mutexx Advertiser. Lies die Regeln jeder "
                            "Community vor dem Posten noch einmal und halte die Termine ein - "
                            "mehrere Beiträge an einem Tag sind das Muster, das als Spam gilt.",
    "campaign.export_verdict": "Regeln",
    "campaign.export_where": "Wo",
    "update.title": "Update {version} verfügbar",
    "update.installed": "Installiert: {version}",
    "update.admin_note": "Windows fragt einmal nach Administratorrechten - die App liegt unter "
                         "Program Files. Deine Daten bleiben unberührt.",
    "update.install": "Jetzt installieren",
    "update.retry": "Erneut versuchen",
    "update.later": "Später",
    "update.downloading": "{done} von {total} MB - {percent} %",
    "update.downloading_unknown": "{done} MB heruntergeladen",
    "update.installing": "Wird installiert - die App startet gleich von selbst neu.",
    "update.failed": "Das Update ist fehlgeschlagen: {error}",
    "update.tag": "Update {version}",
    "update.check": "Nach Updates suchen",
    "update.checking": "Suche ...",
    "update.up_to_date": "Du hast die neueste Version ({version}).",
    "update.check_failed": "Die Suche nach Updates ist fehlgeschlagen: {error}",
    "settings.version": "Version",
    "claudeai.button": "per Chat",
    "claudeai.analyse": "Per Chat analysieren",
    "claudeai.strategy": "Zusammenfassung per Chat",
    "claudeai.seeds": "Vorschläge per Chat",
    "claudeai.title.draft": "Diesen Beitrag in deinem KI-Chat schreiben",
    "claudeai.title.asset": "Diese Werbetexte in deinem KI-Chat schreiben",
    "claudeai.title.analysis": "Das Produkt in deinem KI-Chat analysieren",
    "claudeai.title.strategy": "Die Strategie in deinem KI-Chat zusammenfassen",
    "claudeai.title.seeds": "Startpunkte in deinem KI-Chat vorschlagen",
    "claudeai.intro": "Nutzt dein eigenes Abo - Claude, ChatGPT oder Gemini - statt eines "
                      "API-Schlüssels. Keiner der Anbieter erlaubt anderen Apps, ein Abo in "
                      "deinem Namen zu nutzen; deshalb geht der Auftrag in den Chat, und du "
                      "schickst ihn dort selbst ab. Danach die ganze Antwort hierher "
                      "zurückkopieren - sie wird genauso geprüft wie eine Antwort der API.",
    "claudeai.pick": "Wohin",
    "claudeai.service.claudeai": "Claude (Web)",
    "claudeai.service.claudeapp": "Claude-App",
    "claudeai.service.chatgpt": "ChatGPT",
    "claudeai.service.gemini": "Gemini",
    "claudeai.copy_open": "{service} mit dem Auftrag öffnen",
    "claudeai.copy_open_paste": "Auftrag kopieren und {service} öffnen",
    "claudeai.copied": "Geöffnet, der Auftrag ist schon eingefügt - dort abschicken. Er liegt "
                       "auch in der Zwischenablage.",
    "claudeai.copied_paste": "Kopiert. Im Chat einfügen (Strg+V) und abschicken.",
    "claudeai.show": "Auftrag anzeigen ({count} Zeichen)",
    "claudeai.step2": "Die ganze Antwort einfügen - das JSON sucht die App selbst heraus.",
    "claudeai.answer_ph": "Die Antwort aus dem Chat ...",
    "claudeai.apply": "Antwort übernehmen",
    "claudeai.applied": "Die Antwort wurde übernommen.",
    "claudeai.nothing_to_ask": "Hier gibt es nichts, was die KI gefragt werden müsste.",
    "assets.source.claudeai": "Claude-Chat",
    "assets.source.chat_claudeai": "Claude-Chat",
    "assets.source.chat_chatgpt": "ChatGPT-Chat",
    "assets.source.chat_gemini": "Gemini-Chat",
    "assets.source.gemini": "Gemini-API",
    "assets.source.anthropic": "Claude-API",
    "assets.source.openai": "OpenAI-API",
    "overview.use_ai": "KI verwenden (Schlüssel hinterlegt)",
    "overview.no_ai": "Ohne KI-Schlüssel arbeitet der Durchlauf mit Vorlagen. Für KI-Texte "
                      "unter Einstellungen einen Schlüssel für Claude, OpenAI oder Gemini "
                      "hinterlegen - oder dein eigenes Abo nutzen: die Knöpfe „per Chat“ bei "
                      "Analyse, Strategie, Werbemitteln und jedem Entwurf.",
    "settings.anthropic": "KI-Anbieter (optional)",
    "settings.anthropic_hint": "Ohne Schlüssel arbeitet die App mit Vorlagen. Mit Schlüssel - "
                               "Claude, OpenAI oder Google Gemini - werden Analyse, "
                               "Strategie-Zusammenfassung, Entwürfe und Werbetexte frei "
                               "geschrieben. Gemini-Schlüssel aus Google AI Studio haben ein "
                               "kostenloses Kontingent. Kein Schlüssel, aber ein Abo? Die Knöpfe "
                               "„per Chat“ bringen jeden Auftrag zu Claude, ChatGPT oder Gemini.",
    "settings.provider": "Anbieter",
    "settings.ai_test": "Testen",
    "settings.ai_ok": "{provider} antwortet ({model}).",
    "settings.get_key": "Schlüssel holen",
    "error.no_api_key": "Kein KI-Schlüssel hinterlegt. Unter Einstellungen einen eintragen - "
                        "oder „per Chat“ nutzen.",
    "error.ai_status": "{provider} antwortete mit {status}: {detail}",
    "seeds.needs_key": "Dafür braucht es einen KI-Schlüssel in den Einstellungen - oder "
                       "„Vorschläge per Chat“.",
    "run.skipped.seeds_no_key": "Kein Vorschlag für die Startlisten: dafür braucht es einen "
                                "KI-Schlüssel. Subreddits und Foren unter Startlisten selbst "
                                "eintragen oder „Vorschläge per Chat“ nutzen.",
    "analysis.step.api": "Freie Analyse per KI",
    "account.title": "Mutexx Konto",
    "account.optional": "freiwillig",
    "account.local_only": "nicht angemeldet - alles bleibt lokal",
    "account.pitch": "Ein Konto für alle Mutexx-Apps. Angemeldet gleichen sich deine "
                     "Produkte und Kampagnen zwischen deinen Rechnern ab - auch der Verlauf, "
                     "gegen den der Schutzschalter zählt, damit ein zweiter Rechner nie eine "
                     "Community vorschlägt, in der du gestern gepostet hast.",
    "account.never_synced": "Nie abgeglichen: API-Schlüssel, Reddit-Secret, Mastodon-Token "
                            "und Discord-Webhooks. Sie bleiben auf diesem Rechner.",
    "account.display_name": "Anzeigename",
    "account.email": "E-Mail",
    "account.password": "Passwort",
    "account.sign_in": "Anmelden",
    "account.create": "Konto anlegen",
    "account.no_account": "Noch kein Konto? Jetzt anlegen",
    "account.have_one": "Schon ein Konto? Anmelden",
    "account.welcome": "Angemeldet. Abgleich läuft ...",
    "account.check_inbox": "Fast geschafft - bestätige die E-Mail an {email} und melde dich "
                           "dann an.",
    "account.connected": "verbunden",
    "account.what_syncs": "Produktprofile, Startlisten, Analyse, Strategie, Werbemittel, "
                          "Communities, Kampagne und Verlauf gleichen sich alle paar Minuten im "
                          "Hintergrund ab. Schlüssel und Passwörter verlassen diesen Rechner nie.",
    "account.signed_in_as": "angemeldet als",
    "account.this_device": "dieses Gerät",
    "account.sync_now": "Jetzt abgleichen",
    "account.syncing": "gleicht ab ...",
    "account.synced_short": "Abgleich an",
    "account.never": "Noch nicht abgeglichen.",
    "account.last_ok": "Letzter Abgleich {when}: {pulled} empfangen, {pushed} gesendet.",
    "account.conflicts": "{count} gleichzeitig auf zwei Geräten bearbeitet - die Fassung des "
                         "anderen Geräts gilt, deine liegt unter data/account/conflicts.",
    "account.last_offline": "Letzter Versuch {when}: keine Verbindung. Änderungen bleiben hier "
                            "und gehen mit dem nächsten Abgleich raus.",
    "account.last_error": "Letzter Versuch {when} fehlgeschlagen: {error}",
    "account.sign_out": "Abmelden",
    "account.sign_out_title": "Vom Mutexx Konto abmelden?",
    "account.sign_out_body": "Deine Daten bleiben auf diesem Rechner. Sie gleichen sich nur "
                             "nicht mehr ab.",
    "account.signed_out": "Abgemeldet.",
    "account.missing_fields": "Bitte E-Mail und Passwort angeben.",
    "account.password_short": "Das Passwort braucht mindestens 8 Zeichen.",
    "account.wrong_credentials": "E-Mail oder Passwort stimmt nicht.",
    "account.not_confirmed": "Die E-Mail-Adresse dieses Kontos ist noch nicht bestätigt - "
                             "bitte die Bestätigungsmail suchen.",
    "account.signup_failed": "Das Konto ließ sich nicht anlegen: {error}",
    "account.not_signed_in": "Nicht angemeldet.",
    "account.expired": "Die Sitzung ist abgelaufen - bitte neu anmelden.",
    "account.unauthorized": "Der Kontoserver hat die Anfrage abgelehnt - bitte neu anmelden.",
    "account.offline": "Keine Verbindung zum Kontoserver ({error}).",
    "account.failed": "Abgleich fehlgeschlagen: {error}",

    "error.network": "Keine Verbindung zur App. Ist das Fenster mit dem Server noch offen?",
    "error.forbidden_origin": "Abgelehnt: Die Anfrage kam nicht von der eigenen Seite der App.",
    "error.webhook_url": "Eine Webhook-URL beginnt mit https://",
    "error.api_refused": "Das Modell hat diese Anfrage abgelehnt.",
    "error.api_truncated": "Die Antwort des Modells brach ab, bevor das JSON vollständig war.",

    "reddit.no_credentials": "Kein Reddit-API-Zugang hinterlegt. Reddit beantwortet Anfragen "
                             "ohne freigegebene, registrierte App mit 403. Zugang beantragen, "
                             "unter reddit.com/prefs/apps eine App vom Typ 'script' anlegen und "
                             "Client-ID und Secret in den Einstellungen eintragen.",
    "reddit.no_token": "Reddit hat kein Token ausgestellt. Details: {details}",
    "reddit.no_token_need_bot": "Reddit hat kein Token ausgestellt. Für Script-Apps verlangt "
                                "Reddit inzwischen meist ein eigenes Bot-Konto: eines anlegen, "
                                "unter prefs/apps als Developer der App eintragen und hier unter "
                                "„Bot-Konto“ hinterlegen. Details: {details}",
    "reddit.no_token_check": "Reddit hat kein Token ausgestellt. Prüfe die Client-ID (klein "
                             "UNTER dem App-Namen), das Secret und ob das Bot-Konto als "
                             "Developer der App eingetragen ist. Bei Zwei-Faktor-Anmeldung wird "
                             "das Passwort als 'passwort:2facode' angegeben. Details: {details}",
    "reddit.no_read_access": "Token erhalten, aber kein Lesezugriff. Bitte App-Typ 'script' "
                             "prüfen.",
    "reddit.connected": "Verbindung zur Reddit-API steht (Verfahren: {mode}).",
}
