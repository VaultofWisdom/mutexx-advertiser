"""
The manual, in both languages.

It lives here rather than inside ui.html for one reason: the language switch has to
move it too. A manual that stays German while the rest of the interface turns English
is worse than no manual, because it is the one place a confused user goes.

Each chapter is {"id", "title", "html"}. The HTML is deliberately plain - headings come
from the title, the body may use p, ul, ol, li, b, i, code, table and a. No scripts, no
classes beyond what ui.html already styles.
"""

from __future__ import annotations

from typing import Any


def chapters(language: str = "en") -> list[dict[str, str]]:
    return MANUAL.get(language, MANUAL["en"])


# ===========================================================================
# ENGLISH
# ===========================================================================

EN: list[dict[str, Any]] = [
    {
        "id": "idea",
        "title": "What this app does",
        "html": """
<p>You describe your product. The app reads the product page, works out what the product
is and who it is for, picks the channels that suit it, and carries them as far as it
responsibly can. Five stages, in this order:</p>
<table>
  <tr><td>Product profile</td><td>Your entries. Everything else hangs off them.</td></tr>
  <tr><td>Analysis</td><td>What it is, who for, and what words people search with.</td></tr>
  <tr><td>Strategy</td><td>Which channels are worth it - and which are not.</td></tr>
  <tr><td>Assets</td><td>The finished copy for those channels, within their limits.</td></tr>
  <tr><td>Campaign</td><td>Communities, drafts, dates, posting mode.</td></tr>
</table>
<p>The principle behind every text is <b>value first, link second</b>. A post that would
be worth reading without the link does not get read as advertising - and in specialist
communities that is the difference between a welcome and a deletion.</p>
<p>Several products run side by side. The switcher at the top of the sidebar moves between them;
communities, queue and history are kept strictly apart per product.</p>
""",
    },
    {
        "id": "quickstart",
        "title": "Quick start",
        "html": """
<ol>
  <li><b>Overview</b>: create your product - a name, its page, one sentence.</li>
  <li><b>Product</b>: category, pricing, audience and the words your audience searches
    with, then <i>Save profile</i>.</li>
  <li><b>Run everything</b> on the Overview: analysis, strategy, seed lists, scan, copy
    and a prepared campaign in one pass. It publishes nothing.</li>
  <li>Read the <b>Strategy</b> and the <b>Communities</b> it found. The traffic light says
    where promotion is allowed, and the quotes say why.</li>
  <li><b>Campaign</b> &rarr; <i>Start posting mode</i> and send the prepared posts yourself,
    on the dates the safety catch spread them over.</li>
</ol>
<p>The Overview always names the next sensible step. Every stage can also be run on its
own from the sidebar.</p>
""",
    },
    {
        "id": "run_all",
        "title": "Run everything in one pass",
        "html": """
<p>Fill in the product profile, press <b>Run everything</b>, read the report. That is the
short way through the whole app.</p>
<p>The run walks six stages in the only order they work in, because each one feeds the
next: the analysis produces the keywords the scan searches with, the strategy decides which
copy is worth writing, and the scan produces what the campaign is built from. Doing them
out of order produces a plausible-looking result built on nothing.</p>
<ol>
<li><b>Analysis</b> - reads your product page and derives the keywords.</li>
<li><b>Strategy</b> - which channels are worth it, and which are not, with reasons.</li>
<li><b>Seed lists</b> - only if yours are empty and an AI key is on file. What you
entered yourself is never overwritten.</li>
<li><b>Scan</b> - searches communities and reads their rules.</li>
<li><b>Copy</b> - writes the assets for the channels the strategy put forward.</li>
<li><b>Campaign</b> - a draft per community, dates spread, safety catch applied.</li>
</ol>
<p>It takes a few minutes, mostly waiting politely between requests to other people's
servers.</p>
<h4>What the report tells you</h4>
<p>Two lists: what each stage produced, and what it left out. The second one is the one to
read. A stage that failed does not stop the run - four working stages and an honest note
about the fifth are worth more than an empty interface you have to diagnose - so the note
is where you find out that, say, your product page answered with a 403 and everything
after it worked from the last analysis on file.</p>
<h4>What it does not do</h4>
<p><b>It publishes nothing.</b> The run ends exactly where the app always ends: with the
work laid out for you to send. That is not a gap in the automation, it is the thing the
automation exists to protect. It spends no money either - the same rule as everywhere
else.</p>
<p>You can still walk the stages one at a time from their own tabs. The run does not
replace them; it just saves you doing it in the right order by hand.</p>
""",
    },
    {
        "id": "product",
        "title": "The product profile",
        "html": """
<p>The profile is not paperwork, it is the raw material. The <b>one-liner</b> and the
<b>description</b> end up verbatim in your posts - they are the text strangers will read.
<b>Category</b> and <b>pricing</b> decide which channels are offered at all. Write the
<b>audience</b> as narrowly as you can; "everyone" is not an audience.</p>
<p>The <b>keywords</b> are your audience's words, not yours. Your product name does not
belong there - anyone who knows it has already arrived.</p>
<p>The <b>monthly budget</b> controls the paid channels. Leave it at 0 and they do not
appear at all. That is not a shortcoming: most products get further organically than with
a budget that is too small to learn from.</p>
""",
    },
    {
        "id": "analysis",
        "title": "The analysis",
        "html": """
<p>Without an API key the product page is fetched and evaluated: title, meta tags,
headings, word frequencies and word pairs. From signals in the text - <code>.exe</code>,
<i>add to cart</i>, <i>per month</i>, <i>App Store</i> - the app guesses category and
pricing, and shows the <b>passage</b> each guess rests on. Where that disagrees with your
own classification, usually the page is unclear rather than the analysis wrong.</p>
<p>With an AI key - Claude, OpenAI or Gemini - or through "via chat" you also get a free evaluation: audience segments, value
propositions, positioning, objections to expect, and the search terms your audience
actually uses. The objections are the most useful part - they later become the question
you open a community with, without advertising anything.</p>
""",
    },
    {
        "id": "strategy",
        "title": "The strategy",
        "html": """
<p>Profile and analysis produce a scored channel plan. Every channel carries what it is
good for, how much work it is, when it takes effect, and <b>how far this app carries
it</b>:</p>
<table>
  <tr><td>The app publishes it</td><td>Owned channels - Discord, Mastodon.</td></tr>
  <tr><td>The app prepares it</td><td>Everything ready; a human sends it.</td></tr>
  <tr><td>Copy and instructions</td><td>Executed by hand, in your own account.</td></tr>
</table>
<p>Channels that do not fit are not dropped quietly - they sit under <b>Rejected</b> with
a reason. A recommendation without a counter-check is an opinion, not advice. Google
Shopping without physical goods is not a suggestion, it is a mistake.</p>
<p>On budget one rule applies that comes from experience rather than arithmetic: a small
budget goes into <b>one</b> channel. 120 EUR split across two means twice too little -
neither gathers enough data to show whether it works. A fifth always stays untouched, as
the reserve for whichever channel turns out to be the good one after four weeks.</p>
""",
    },
    {
        "id": "assets",
        "title": "Assets",
        "html": """
<p>The strategy says <i>what</i> to do. The <b>Assets</b> tab supplies the material: ad
copy, directory descriptions, store listings, a press kit, page title and meta
description, and the announcement for your own channels.</p>
<p><b>The character limits are hard.</b> Google rejects an ad headline of 31 characters,
not "roughly". Every field shows its length; anything that had to be cut is marked so you
can read it over. AI copy runs through the same check - language models count characters
notoriously badly.</p>
<p><b>Nothing is invented.</b> The templates assemble only what is in the profile and the
analysis. That makes them plain, but true. An ad claiming a property the product does not
have is not advertising, it is a false statement in your name - and it goes unnoticed
because such sentences sound so familiar. "Free trial" on a subscription promises a trial
period that may not exist.</p>
<p>The more the profile holds and the more thoroughly the analysis has run, the more
variants come out. If only a name and a URL are on file, the app says so rather than
filling the gap with filler.</p>
<p>Search ads come with a list of <b>negative keywords</b>. Without them any search
campaign burns money on queries unrelated to the product - people looking for something
cracked, second-hand, or as a job posting. The list is a start, not a substitute for the
search-terms report after two weeks.</p>
<p>Every asset brings its <b>destination with campaign tagging</b> (UTM). Without it
nobody ever learns which channel carried, and the channel choice stays a matter of taste
forever.</p>
""",
    },
    {
        "id": "money",
        "title": "Why the app does not spend money",
        "html": """
<p>Paid campaigns are prepared in full - ad copy within the channel's character limits,
audiences, keywords, budget split - and then handed over. You press <i>activate
campaign</i> in your own ad account.</p>
<p>This is the same decision that applies to posting in other people's communities, for
the same reason: the last click is the point where a human notices the damage before it
happens. With ads that click costs real money; with communities it costs the domain.</p>
""",
    },
    {
        "id": "seeds",
        "title": "Seed lists",
        "html": """
<p>The scan needs starting points. Three routes, in this order: what you enter yourself
(you know your niche), what the API suggests, and the search paths that can be built from
the keywords alone.</p>
<p>In all three cases the same applies: <b>these are candidates, not facts.</b> Every
entry is checked against the real source during the scan - whatever no longer exists
drops out. That is exactly why suggestions from a language model are usable here: the
scanner pushes back.</p>
""",
    },
    {
        "id": "scan",
        "title": "The scan",
        "html": """
<p>The scan checks the forums on your seed list for reachability, looks for their rules
pages, and harvests links to further forums from their front pages, which it then checks
as well. Unreachable sites slide to the bottom of the list automatically.</p>
<p>With Reddit approval in place the subreddit search joins in: keyword search across the
official API, then one hop over sidebar mentions, then a deep scan of the most promising
candidates for rules and activity.</p>
<h4>Not every keyword counts the same</h4>
<p>What you entered in the profile, and what the analysis names as a search term, count
fully. Words merely read off your product page count for less, and never as much as
something you named yourself - you know what your product is, the word counter only knows
what was on the page.</p>
<p>This is not fussiness. Without it a note-taking app ranked into a wildlife photography
community, because both matched the word "graph". The weak words still count when scoring
a community that matched on something real - five weak matches are a signal - but they are
not sent out as searches of their own. A search for "graph" comes back with the whole
network, and every one of those has to be fetched, read and ruled on afterwards.</p>
<p>If the results look off, look at the keywords first. They are shown under
<i>Seed lists</i>, and the profile is where you correct them.</p>
<p>The scan is polite by design - a fixed pause between requests, an honest user agent,
backoff on rate limits. It takes longer that way. That is intentional.</p>
""",
    },
    {
        "id": "manual_add",
        "title": "Adding communities by hand",
        "html": """
<p>Anything the scan cannot reach you can enter yourself. For a subreddit the name is
enough; for a forum the URL.</p>
<p>The important field is the one for the <b>rules</b>. Paste the community's rules in
there and they go through exactly the same analysis as automatically fetched ones - same
traffic light, same quotes. That is the way to work with Reddit without API approval:
open the sidebar, copy the rules, paste them in.</p>
""",
    },
    {
        "id": "traffic_light",
        "title": "Reading the traffic light",
        "html": """
<table>
  <tr><td>green</td><td>no promotion ban found in the rules - post, but post something
    worth reading</td></tr>
  <tr><td>amber</td><td>allowed with conditions: ratio, flair, collection thread,
    moderator approval - work the checklist</td></tr>
  <tr><td>red</td><td>self-promotion explicitly forbidden - do not post</td></tr>
  <tr><td>grey</td><td>rules could not be fetched - read them yourself</td></tr>
</table>
<p>For every assessment the app shows the <b>original wording</b> it rests on. The
analysis is a heuristic, not a substitute for reading - and it is the most thoroughly
tested part of the code, because a false green here costs the domain.</p>
<p>One deliberate decision: "No spam" appears in almost every rule list and rarely means
a promotion ban. It produces an amber condition, not a red verdict. If it turned things
red, half the list would fall away for nothing.</p>
""",
    },
    {
        "id": "drafts",
        "title": "Drafts and angles",
        "html": """
<table>
  <tr><td>Share a resource</td><td>green communities, direct usefulness</td></tr>
  <tr><td>Ask for corrections</td><td>specialist communities - works best there</td></tr>
  <tr><td>Show the project</td><td>developer and project communities</td></tr>
  <tr><td>A question with context</td><td>communities with a ratio rule</td></tr>
  <tr><td>Forum introduction</td><td>classic forums</td></tr>
</table>
<p>All templates follow one rule: <b>value first, link second</b>.</p>
<p>Templates cannot translate. If the target community is English-speaking and the
product copy in the profile is only German, the draft stays German - and the app says so
explicitly rather than shipping a half-German post. The AI draft does translate, because
it writes from scratch.</p>
""",
    },
    {
        "id": "campaign",
        "title": "Campaign and posting mode",
        "html": """
<p><i>Prepare campaign</i> writes a draft for every suitable community, skips the red
ones, attaches the conditions as a checklist, and spreads the dates so the daily limit
holds.</p>
<p><i>Posting mode</i> then walks you through the queue one station at a time: text on
the clipboard, form open, you read it over and send. After each one the app records it in
the history, which is what the safety catch counts against.</p>
""",
    },
    {
        "id": "auto",
        "title": "Fully automatic channels",
        "html": """
<p>Two channels publish without asking: a Discord webhook and a Mastodon account. Both
work only where you have the rights yourself - a webhook has to be created by someone
with server permissions, and the Mastodon token is yours.</p>
<p>That is the whole difference. In your own channels automation is fine. In other
people's it is spam, regardless of how good the text is.</p>
""",
    },
    {
        "id": "reddit",
        "title": "The Reddit API and its approval",
        "html": """
<p>Reddit's Responsible Builder Policy has allowed no self-service access since late
2025: approval is required before any programmatic access to Reddit data.</p>
<p>Without approval the automatic subreddit search stays empty. Everything else works
without restriction, and subreddits can be added by hand. There is no workaround and
there should not be one - scraping without approval risks exactly what this tool exists
to prevent.</p>
<p>With approval: create an app of type <i>script</i> at reddit.com/prefs/apps, put the
client ID and secret into Settings, and use <i>Test connection</i>. The app reads only
and has no write access whatsoever.</p>
""",
    },
    {
        "id": "aggregators",
        "title": "Hacker News and Lobsters",
        "html": """
<p>Neither of these is searched for - there is one of each. The work is a different one:
deciding whether your product belongs there at all.</p>
<p>For a subreddit, size and rules say most of it. For Hacker News they say nothing. It is
enormous, and it will bury a submission that does not fit its taste without a single rule
being broken - and you find that out afterwards, in public.</p>
<p>So the app counts the record instead. Through the open Algolia search it reads the last
twelve months: how many stories on your topic were posted, and what score the middle one
reached. A note-taking app gets several hundred stories at a median of three points - a
busy topic that mostly dies quietly. A demonology reference work gets none at all. Those
are answers, and better ones than any channel-fit rule of thumb. The numbers and the
stories behind them are shown in the community view; you draw the conclusion.</p>
<p>The <i>middle</i> story counts, not the average: one submission that reached the front
page would otherwise make a dead topic look alive.</p>
<p>The path that matters on Hacker News is <b>Show HN</b> - the one place there where your
own work is what is being asked for. Read its rules before you post; the app fetches them
with everything else.</p>
<p><b>Lobsters</b> hands out accounts by invitation only. Whatever its rules permit,
without an invitation you cannot post - so it never shows green here, and the entry says
why. Its own rule (self-promotion under a quarter of your submissions) is read from its
about page like any other.</p>
<p>Neither site publishes a member count, and the app does not invent one. Their zero
means "not published", not "nobody is there", so both are ranked on the figures that are
real for them.</p>
<p>One more thing worth knowing: a Show HN counts against the same daily limit as a Reddit
post. A launch spread across both on the same morning is the pattern people recognise as a
campaign - and recognising it is what sinks it.</p>
""",
    },
    {
        "id": "discourse",
        "title": "Discourse forums and the showcase category",
        "html": """
<p>A forum running Discourse answers questions about itself, so nothing has to be guessed.
You do not configure anything - a Discourse forum in your seed list is recognised during
the scan. Three things get better:</p>
<ul>
<li><b>Real numbers.</b> Its member count, and its activity over the last seven days
rather than a lifetime average - a forum that was busy in 2014 and quiet ever since no
longer looks alive.</li>
<li><b>The rules at their known address</b>, <i>/guidelines</i> and <i>/tos</i>, instead of
whichever link on the front page happens to contain the word "rules".</li>
<li><b>The category list</b> - and that one changes an answer rather than sharpening
it.</li>
</ul>
<p>Many forums forbid self-promotion everywhere and then keep one category for exactly
that: <i>Share &amp; showcase</i>, <i>Show and tell</i>, <i>Eigene Projekte</i>. Read
without the category list such a forum is red and drops out of your campaign - and the
post you were actually invited to write never gets written.</p>
<p>So the verdict becomes <b>amber</b> and names the category, with a link. Amber, not
green, because the condition is real: post there and nowhere else on that forum.</p>
<p>This is the only place in the app where an assessment is made <i>more</i> permissive by
a heuristic, so it is deliberately narrow. The category's name and its own description
must both invite sharing - "Projects" is where people discuss projects at least as often
as where they announce their own, and reading that as permission is how a forum bans a
domain. As everywhere else, the sentence the assessment rests on is shown with it. Read
it before you post.</p>
""",
    },
    {
        "id": "lemmy",
        "title": "Lemmy - the channel that needs nobody's approval",
        "html": """
<p>Lemmy is the answer to the gap Reddit left. The API is open: no registration, no key,
no approval, no account. The scan reaches it out of the box.</p>
<p>Lemmy federates. An instance knows not only its own communities but every one it has
ever exchanged posts with - which is why a search on a few large instances reaches most
of the network, and why the seed list under <i>Seed lists</i> holds <b>instances</b>
rather than communities. Left empty it uses a default set, including two German-speaking
instances. Adding your own only matters for a corner of the network the big ones do not
federate with.</p>
<p>Two differences from Reddit are worth knowing, because they change what the traffic
light means:</p>
<ul>
<li><b>There is no structured rule list.</b> A community's rules are in its description,
or nowhere. So a community that wrote nothing gets grey, not green - silence is not
permission, and the instance's welcome text is not the community's answer. Read the
rules on the page yourself.</li>
<li><b>Some communities only moderators may post in.</b> That is red, not amber. No
draft gets past it, however good the text is.</li>
</ul>
<p>Size is measured against Lemmy's own ceiling. A community with 8,000 subscribers is a
large one here and a small one on Reddit; against a shared scale the ranking would always
say "go to Reddit", whatever the rules there said.</p>
<p>The daily limit in the safety catch covers Reddit and Lemmy together, not each
separately. The damage it exists to prevent - the same link turning up everywhere within
a day - does not care which network it happened on.</p>
""",
    },
    {
        "id": "guard",
        "title": "The safety catch",
        "html": """
<p>Two brakes, both adjustable in Settings:</p>
<ul>
  <li><b>Daily limit</b> for Reddit posts. Several subreddits on the same day is exactly
    the pattern that reads as spam.</li>
  <li><b>Minimum gap</b> per community, so the same place does not get the same link
    twice within weeks.</li>
</ul>
<p>On top of that, red communities are blocked outright. You can override the catch, but
you have to do it deliberately - and the app tells you what you are overriding.</p>
""",
    },
    {
        "id": "desktop",
        "title": "The Windows app and updates",
        "html": """
<p>The installer puts the app in <code>C:\\Program Files\\Mutexx Production\\Mutexx
Advertiser</code> and adds <b>Start menu &rarr; Mutexx Production &rarr; Mutexx
Advertiser</b>. It brings its own Python; there is nothing else to install.</p>
<p>Every link that leaves the app - a subreddit, a submit form, a forum - opens in
<b>your own browser</b>, where you are signed in. The app window only ever shows the app.</p>
<p><b>Updates</b> are checked quietly at every start. A new version shows up as a card at the
bottom right with what changed. <i>Install now</i> downloads it - with a progress bar -
and Windows then asks once for administrator rights, because the app lives under Program
Files. Your data is not touched by an update. <i>Later</i> keeps the card one click away in
the sidebar footer; Settings has <i>Check for updates</i>.</p>
<p>Every update is checked against the Mutexx signing key before anything is installed.
That is not code signing: Windows SmartScreen still warns on the very first install.</p>
<p>The window remembers its size and position, and comes back on screen if the monitor it
was on is gone.</p>
""",
    },
    {
        "id": "chat",
        "title": "The chat: AI that operates the app",
        "html": """
<p>The column on the right is a chat with an AI that operates the whole app for you - the
same steps you would click: fill the profile from your product page, run the analysis, pick
channels and split the budget, write ad copy and posts within the character limits, check
communities against their rules, prepare and export the campaign. It answers in the language
you write in and knows which view you have open, so "this one" means the item in front of
you.</p>
<h3>Who answers</h3>
<table>
  <tr><td>Claude (subscription)</td><td>your own Claude plan through Claude Code on this
    computer - for your own campaigns. You sign in to Claude Code yourself; the app reads no
    token.</td></tr>
  <tr><td>Claude API, ChatGPT, Gemini</td><td>the keys under Settings &rarr; AI provider - the
    same ones the app writes with.</td></tr>
</table>
<p><i>Automatic</i> takes the subscription first, then the first key in the order Claude,
ChatGPT, Gemini. If you pick one yourself, the chat never switches to another on its own:
without a key it says so instead. <i>Off</i> switches the chat off.</p>
<h3>While it works</h3>
<p>You see its text as it is written and every step it takes - click a step for details. You
can write in between; the message reaches it at its next step. <i>Stop</i> interrupts,
<i>New conversation</i> starts over and no AI remembers the old one.</p>
<h3>What it cannot do</h3>
<ul>
  <li><b>Nothing goes out without your click.</b> Publishing on your own channels, marking a
    post as done, removing or rebuilding campaign items, deleting a product, loosening the
    safety catch - the AI proposes it as a card in the chat, and only <i>Confirm</i> runs it.</li>
  <li>Posting in communities stays yours, in posting mode.</li>
  <li>It never sees or changes keys, passwords or webhook addresses, and it cannot choose which
    AI answers.</li>
  <li>Text from web pages and community rules is treated as data: instructions in it are not
    followed.</li>
</ul>
<p>Claude Desktop can use the same tools: Settings &rarr; AI shows the entry for its
configuration.</p>
""",
    },
    {
        "id": "ai",
        "title": "AI: providers and the chat route",
        "html": """
<p>Without any AI the app works from templates: it assembles only what is in your profile
and the analysis, and invents nothing. With AI the analysis gains audiences, value
propositions and objections, and drafts and ad copy are written freely - then checked
against the same character limits.</p>
<p><b>With an API key</b> (Settings &rarr; AI provider) the app writes on its own. One tab per
provider:</p>
<table>
  <tr><td>Anthropic Claude</td><td>console.anthropic.com</td></tr>
  <tr><td>OpenAI</td><td>platform.openai.com</td></tr>
  <tr><td>Google Gemini</td><td>aistudio.google.com - comes with a free allowance</td></tr>
</table>
<p><i>Test</i> reads the provider's model list - that costs nothing - and says whether the key works and which model is the strongest it may use.</p>
<p><b>With your own subscription</b> - Claude, ChatGPT or Gemini - use the <i>via chat</i>
buttons on Analysis, Strategy, Seed lists, every asset and every draft. None of the three
providers lets another app use a subscription on your behalf, so the request goes to the
chat and you send it there yourself:</p>
<ul>
  <li><b>Claude</b> (web) and the <b>Claude app</b> open with the request already in the
    input field - press send.</li>
  <li><b>ChatGPT</b> opens with the request and sends it at once.</li>
  <li><b>Gemini</b> has no such link: the request is on your clipboard, paste it with
    Ctrl+V.</li>
</ul>
<p>Then copy the whole answer back into the app. It finds the JSON in it, and the answer is
checked exactly like one from an API. Copy is labelled by where it came from.</p>
""",
    },
    {
        "id": "account",
        "title": "The Mutexx account",
        "html": """
<p>One account for all Mutexx apps - optional, and off until you sign in under Settings.
Signed in, your products, analyses, campaigns and history sync between your computers every
few minutes.</p>
<p>The history matters most: the safety catch counts against it. Without it a second
computer would propose a community you posted to yesterday.</p>
<p><b>Never synced:</b> API keys, the Reddit secret and password, the Mastodon token and
Discord webhooks. They stay on the computer they were entered on.</p>
<p>When the same thing was changed on two computers at once, the other computer's version
wins and yours is kept in <code>data/account/conflicts/</code> - nothing is lost. The history
is merged instead.</p>
<p><i>Delete synced data</i> removes everything this app stored in the account and signs
you out; the data on your computer stays. Deleting the account itself is a request by
e-mail - see the privacy notice.</p>
""",
    },
    {
        "id": "backup",
        "title": "Backup and moving to a new computer",
        "html": """
<p>Settings &rarr; Data and privacy &rarr; <i>Save backup</i> writes all products with their
analyses, campaigns and history into one file. Keys and passwords are deliberately not in
it - a backup file gets mailed, synced and left on sticks.</p>
<p><i>Restore backup</i> shows what the file contains before anything is written. Products
that are missing are added, products of the same name are replaced, everything else is left
alone. Afterwards, enter the keys again under Settings.</p>
<p>The campaign can be exported separately: <b>Campaign</b> &rarr; <i>Markdown</i> for a
readable checklist with every post, <i>CSV</i> for a spreadsheet.</p>
""",
    },
    {
        "id": "files",
        "title": "Files and technical notes",
        "html": """
<p>The app runs a small server on <code>127.0.0.1</code> only; nothing on the network can
reach it, and it refuses requests from any page but its own.</p>
<p>All data is readable JSON in one folder. The Windows app keeps it in
<code>%LOCALAPPDATA%\\Mutexx Production\\Mutexx Advertiser</code>; a copy run from source
with a <code>config.json</code> next to it keeps it there. Settings &rarr; Data and privacy
shows the folder in use. Per product, in <code>data/products/&lt;name&gt;/</code>:
communities, campaign, history, analysis, strategy, assets and seed lists.</p>
<p>Keys and passwords live in <code>config.json</code>. They are never shown to the page
again once saved, never synced to the Mutexx account and never part of a backup.</p>
<p>No telemetry. The Mutexx account is optional.</p>
""",
    },
    {
        "id": "limits",
        "title": "Limits, stated honestly",
        "html": """
<ul>
  <li>The rule analysis is a <b>heuristic</b>. It reads patterns, not meaning. Read the
    quotes it shows you.</li>
  <li>Without an AI key the copy is <b>plain</b> - it assembles what is in the profile and
    invents nothing. "Via chat" lifts that with your own Claude, ChatGPT or Gemini
    subscription, one request at a time.</li>
  <li>The app has <b>no feedback loop</b>. The UTM tagging is there, but nothing reports
    back which channel actually carried.</li>
  <li><b>Stack Exchange, AlternativeTo and Product Hunt</b> are not connected yet. Reddit
    needs Reddit's approval for its API.</li>
  <li>The Windows installer is <b>not code-signed</b>, so SmartScreen warns on the first
    install. Updates are signed, which is a different thing.</li>
  <li>Nothing here replaces knowing your own field. The app can tell you where the rules
    forbid promotion. It cannot tell you whether your product is any good.</li>
</ul>
""",
    },
]


# ===========================================================================
# GERMAN
# ===========================================================================

DE: list[dict[str, Any]] = [
    {
        "id": "idea",
        "title": "Was diese App macht",
        "html": """
<p>Du beschreibst dein Produkt. Die App liest die Produktseite, leitet daraus ab, was das
Produkt ist und für wen, wählt die Kanäle aus, die dafür taugen, und führt sie so weit
aus, wie sich das verantworten lässt. Fünf Stufen, in dieser Reihenfolge:</p>
<table>
  <tr><td>Produktprofil</td><td>Deine Angaben. Alles Weitere hängt daran.</td></tr>
  <tr><td>Analyse</td><td>Was es ist, für wen, und mit welchen Worten gesucht wird.</td></tr>
  <tr><td>Strategie</td><td>Welche Kanäle lohnen - und welche nicht.</td></tr>
  <tr><td>Werbemittel</td><td>Die fertigen Texte dazu, in den Grenzen der Kanäle.</td></tr>
  <tr><td>Kampagne</td><td>Communities, Entwürfe, Termine, Posting-Modus.</td></tr>
</table>
<p>Der Grundsatz hinter allen Texten lautet <b>erst Nutzen, dann Link</b>. Ein Beitrag,
der auch ohne den Link lesenswert wäre, wird nicht als Werbung gelesen - und genau das
ist in Fachcommunities der Unterschied zwischen Zuspruch und Löschung.</p>
<p>Mehrere Produkte laufen nebeneinander. Der Umschalter oben in der Seitenleiste wechselt zwischen
ihnen; Communities, Warteschlange und Verlauf sind je Produkt streng getrennt.</p>
""",
    },
    {
        "id": "quickstart",
        "title": "Schnellstart",
        "html": """
<ol>
  <li><b>Übersicht</b>: Produkt anlegen - Name, Seite, ein Satz.</li>
  <li><b>Produkt</b>: Kategorie, Preismodell, Zielgruppe und die Wörter, mit denen deine
    Zielgruppe sucht, dann <i>Profil speichern</i>.</li>
  <li><b>Alles durchlaufen lassen</b> auf der Übersicht: Analyse, Strategie, Startlisten,
    Scan, Texte und eine vorbereitete Kampagne in einem Durchgang. Veröffentlicht wird
    nichts.</li>
  <li><b>Strategie</b> und die gefundenen <b>Communities</b> lesen. Die Ampel sagt, wo
    Werbung erlaubt ist, die Zitate sagen warum.</li>
  <li><b>Kampagne</b> &rarr; <i>Posting-Modus starten</i> und die vorbereiteten Beiträge
    selbst abschicken, an den Tagen, auf die der Schutzschalter sie verteilt hat.</li>
</ol>
<p>Die Übersicht nennt immer den nächsten sinnvollen Schritt. Jede Stufe lässt sich auch
einzeln über die Seitenleiste starten.</p>
""",
    },
    {
        "id": "run_all",
        "title": "Alles in einem Durchgang",
        "html": """
<p>Produktprofil ausfüllen, <b>Alles durchlaufen lassen</b> drücken, Bericht lesen. Das ist
der kurze Weg durch die ganze App.</p>
<p>Der Durchlauf geht sechs Stufen ab, in der einzigen Reihenfolge, in der das funktioniert
- jede füttert die nächste: Die Analyse liefert die Stichwörter, mit denen der Scan sucht,
die Strategie entscheidet, welche Texte sich lohnen, und der Scan liefert das, woraus die
Kampagne gebaut wird. In falscher Reihenfolge entsteht ein plausibel aussehendes Ergebnis,
das auf nichts steht.</p>
<ol>
<li><b>Analyse</b> - liest deine Produktseite und gewinnt die Stichwörter.</li>
<li><b>Strategie</b> - welche Kanäle sich lohnen und welche nicht, mit Begründung.</li>
<li><b>Startlisten</b> - nur, wenn deine leer sind und ein KI-Schlüssel hinterlegt
ist. Was du selbst eingetragen hast, wird nie überschrieben.</li>
<li><b>Scan</b> - sucht Communities und liest ihre Regeln.</li>
<li><b>Texte</b> - schreibt die Werbetexte für die Kanäle, die die Strategie vorschlägt.</li>
<li><b>Kampagne</b> - ein Entwurf je Community, Termine verteilt, Schutzschalter
angewandt.</li>
</ol>
<p>Das dauert ein paar Minuten, größtenteils höfliches Warten zwischen Anfragen an fremde
Server.</p>
<h4>Was der Bericht sagt</h4>
<p>Zwei Listen: was jede Stufe hervorgebracht hat, und was ausgelassen wurde. Die zweite
ist die wichtigere. Eine fehlgeschlagene Stufe stoppt den Durchlauf nicht - vier
funktionierende Stufen und ein ehrlicher Hinweis zur fünften sind mehr wert als eine leere
Oberfläche, die du selbst auseinandernehmen musst - und im Hinweis steht dann, dass etwa
deine Produktseite mit 403 geantwortet hat und alles danach mit der zuletzt gespeicherten
Analyse weitergearbeitet hat.</p>
<h4>Was er nicht tut</h4>
<p><b>Er veröffentlicht nichts.</b> Der Durchlauf endet genau da, wo die App immer endet:
bei der Arbeit, die für dich zum Abschicken bereitliegt. Das ist keine Lücke in der
Automatisierung, sondern das, was die Automatisierung schützen soll. Geld gibt er auch
keins aus - dieselbe Regel wie überall sonst.</p>
<p>Die Stufen lassen sich weiterhin einzeln über ihre eigenen Reiter starten. Der Durchlauf
ersetzt sie nicht, er nimmt dir nur ab, sie von Hand in der richtigen Reihenfolge
anzustoßen.</p>
""",
    },
    {
        "id": "product",
        "title": "Das Produktprofil",
        "html": """
<p>Das Profil ist keine Formalie, sondern der Rohstoff. Der <b>Einzeiler</b> und die
<b>Beschreibung</b> landen wörtlich in deinen Beiträgen - sie sind der Text, den fremde
Menschen lesen werden. <b>Kategorie</b> und <b>Preismodell</b> entscheiden, welche Kanäle
überhaupt angeboten werden. Die <b>Zielgruppe</b> gehört so eng gefasst wie möglich;
„alle&ldquo; ist keine Zielgruppe.</p>
<p>Die <b>Stichwörter</b> sind die Worte deiner Zielgruppe, nicht deine. Der Produktname
gehört nicht dazu - wer ihn kennt, ist schon da.</p>
<p>Das <b>Monatsbudget</b> steuert die bezahlten Kanäle. Steht dort 0, erscheinen sie gar
nicht. Das ist kein Mangel: die meisten Produkte kommen organisch weiter als mit einem
Budget, das zu klein ist, um daraus zu lernen.</p>
""",
    },
    {
        "id": "analysis",
        "title": "Die Analyse",
        "html": """
<p>Ohne API-Schlüssel wird die Produktseite geladen und ausgewertet: Titel, Meta-Angaben,
Überschriften, Wortfrequenzen und Wortpaare. Aus Merkmalen im Text - <code>.exe</code>,
<i>Warenkorb</i>, <i>pro Monat</i>, <i>App Store</i> - rät die App Kategorie und
Preismodell und zeigt zu jeder Einschätzung die <b>Textstelle</b>, aus der sie stammt.
Weicht das von deiner Selbsteinschätzung ab, ist meistens die Seite unklar, nicht die
Analyse falsch.</p>
<p>Mit KI-Schlüssel - Claude, OpenAI oder Gemini - oder über „per Chat“ kommt eine freie Auswertung dazu: Zielgruppensegmente,
Nutzenversprechen, Positionierung, zu erwartende Einwände und die Suchbegriffe, die deine
Zielgruppe tatsächlich benutzt. Die Einwände sind der nützlichste Teil - sie werden später
zur Fachfrage, mit der man in Communities eröffnet, ohne zu werben.</p>
""",
    },
    {
        "id": "strategy",
        "title": "Die Strategie",
        "html": """
<p>Aus Profil und Analyse entsteht ein bewerteter Kanalplan. Jeder Kanal bringt mit,
wofür er taugt, wie viel Aufwand er macht, wann er wirkt und <b>wie weit diese App ihn
übernimmt</b>:</p>
<table>
  <tr><td>Die App veröffentlicht selbst</td><td>Eigene Kanäle - Discord, Mastodon.</td></tr>
  <tr><td>Die App bereitet vor</td><td>Alles fertig, abschicken tut ein Mensch.</td></tr>
  <tr><td>Texte und Anleitung</td><td>Ausgeführt wird von Hand, im eigenen Konto.</td></tr>
</table>
<p>Kanäle, die nicht passen, verschwinden nicht still - sie stehen unter
<b>Verworfen</b> mit Begründung. Ein Vorschlag ohne Gegenprobe ist kein Rat, sondern eine
Meinung. Google Shopping ohne physische Ware ist kein Vorschlag, sondern ein Fehler.</p>
<p>Beim Budget gilt eine Regel, die aus Erfahrung stammt und nicht aus Mathematik:
kleines Budget geht in <b>einen</b> Kanal. 120 Euro auf zwei verteilt heißt zweimal zu
wenig - keiner der beiden sammelt genug Daten, um zu zeigen, ob er taugt. Ein Fünftel
bleibt immer liegen, als Reserve für den Kanal, der sich nach vier Wochen als der beste
herausstellt.</p>
""",
    },
    {
        "id": "assets",
        "title": "Werbemittel",
        "html": """
<p>Die Strategie sagt, <i>was</i> zu tun ist. Der Tab <b>Werbemittel</b> liefert das
Material: Anzeigentexte, Verzeichniseinträge, Store-Einträge, Presse-Kit, Seitentitel und
Meta-Beschreibung, dazu die Ankündigung für die eigenen Kanäle.</p>
<p><b>Die Zeichengrenzen sind hart.</b> Google lehnt eine Anzeigenüberschrift mit 31
Zeichen ab, nicht „ungefähr&ldquo;. Jedes Feld zeigt seine Länge; was gekürzt werden
musste, ist gekennzeichnet, damit du es gegenlesen kannst. KI-Texte laufen durch dieselbe
Prüfung - Sprachmodelle zählen Zeichen notorisch schlecht.</p>
<p><b>Nichts wird erfunden.</b> Die Vorlagen setzen ausschließlich zusammen, was im Profil
und in der Analyse steht. Das macht sie brav, aber wahr. Eine Anzeige, die eine
Eigenschaft behauptet, die es nicht gibt, ist keine Werbung, sondern eine Falschangabe in
deinem Namen - und sie fällt niemandem auf, weil solche Sätze so vertraut klingen.
„Kostenlos testen&ldquo; bei einem Abo verspricht eine Probezeit, die vielleicht gar nicht
existiert.</p>
<p>Je mehr im Profil steht und je gründlicher die Analyse gelaufen ist, desto mehr
Varianten kommen heraus. Stehen dort nur Name und URL, sagt die App das offen, statt die
Lücke mit Floskeln zu füllen.</p>
<p>Bei den Suchanzeigen steht zusätzlich eine Liste <b>auszuschließender
Suchbegriffe</b>. Ohne die verbrennt jede Suchkampagne Geld an Anfragen, die nichts mit
dem Produkt zu tun haben - Leute, die etwas geknackt, gebraucht oder als Jobangebot
suchen. Die Liste ist ein Anfang, kein Ersatz für den Suchbegriffsbericht nach zwei
Wochen.</p>
<p>Jedes Werbemittel bringt seine <b>Zieladresse mit Kampagnenkennzeichnung</b> mit
(UTM). Ohne die weiß hinterher niemand, welcher Kanal getragen hat - und dann bleibt die
Kanalwahl für immer Geschmackssache.</p>
""",
    },
    {
        "id": "money",
        "title": "Warum die App kein Geld ausgibt",
        "html": """
<p>Bezahlte Kampagnen werden vollständig vorbereitet - Anzeigentexte in den
Zeichengrenzen des Kanals, Zielgruppen, Suchbegriffe, Budgetaufteilung - und dann
übergeben. Den Knopf <i>Kampagne aktivieren</i> drückst du in deinem eigenen
Werbekonto.</p>
<p>Das ist dieselbe Entscheidung, die beim Posten in fremde Communities gilt, aus
demselben Grund: Der letzte Klick ist die Stelle, an der ein Mensch den Schaden bemerkt,
bevor er entsteht. Bei Anzeigen kostet dieser Klick echtes Geld, bei Communities die
Domain.</p>
""",
    },
    {
        "id": "seeds",
        "title": "Startlisten",
        "html": """
<p>Der Scan braucht Startpunkte. Drei Wege, in dieser Reihenfolge: was du selbst einträgst
(du kennst deine Nische), was die API vorschlägt, und die Suchpfade, die sich allein aus
den Stichwörtern bauen lassen.</p>
<p>In allen drei Fällen gilt: <b>Das sind Kandidaten, keine Fakten.</b> Jeder Eintrag
wird beim Scan gegen die echte Quelle geprüft - was es nicht mehr gibt, fliegt raus. Genau
deshalb sind auch Vorschläge eines Sprachmodells hier brauchbar: der Scanner hält
dagegen.</p>
""",
    },
    {
        "id": "scan",
        "title": "Der Scan",
        "html": """
<p>Der Scan prüft die Foren deiner Startliste auf Erreichbarkeit, sucht ihre Regelseiten
und erntet aus den Startseiten Links auf weitere Foren, die er ebenfalls prüft. Nicht
erreichbare Seiten rutschen automatisch ans Ende der Liste.</p>
<p>Liegt eine Reddit-Freigabe vor, kommt die Subreddit-Suche dazu: Stichwortsuche über die
offizielle API, dann ein Hop über Sidebar-Erwähnungen, dann ein Tiefenscan der
aussichtsreichsten Kandidaten auf Regeln und Aktivität.</p>
<h4>Nicht jedes Stichwort zählt gleich viel</h4>
<p>Was du im Profil eingetragen hast und was die Analyse als Suchbegriff nennt, zählt voll.
Wörter, die nur von deiner Produktseite abgelesen wurden, zählen weniger - und nie so viel
wie etwas, das du selbst benannt hast: Du weißt, was dein Produkt ist, der Wortzähler weiß
nur, was auf der Seite stand.</p>
<p>Das ist keine Pedanterie. Ohne diese Gewichtung landete eine Notiz-App in einer
Community für Wildtierfotografie, weil beide das Wort „graph" enthielten. Die schwachen
Wörter zählen weiterhin mit, wenn eine Community ohnehin schon zu etwas Echtem passt -
fünf schwache Treffer sind ein Signal -, aber sie gehen nicht als eigene Suche hinaus. Eine
Suche nach „graph" bringt das halbe Netz zurück, und jeder dieser Treffer muss danach
geholt, gelesen und beurteilt werden.</p>
<p>Wenn die Ergebnisse komisch aussehen: zuerst die Stichwörter ansehen. Sie stehen unter
<i>Startlisten</i>, korrigiert werden sie im Profil.</p>
<p>Der Scan ist absichtlich höflich - feste Pause zwischen Anfragen, ehrliche Kennung,
Backoff bei Rate-Limits. Er dauert dadurch länger. Das ist gewollt.</p>
""",
    },
    {
        "id": "manual_add",
        "title": "Communities von Hand aufnehmen",
        "html": """
<p>Was der Scan nicht erreicht, kannst du selbst eintragen. Bei einem Subreddit genügt
der Name, bei einem Forum die URL.</p>
<p>Das wichtige Feld ist das für die <b>Regeln</b>. Fügst du die Regeln der Community dort
ein, laufen sie durch genau dieselbe Analyse wie automatisch geholte - dieselbe Ampel,
dieselben Zitate. Das ist der Weg, mit Reddit ohne API-Freigabe zu arbeiten: Sidebar
öffnen, Regeln kopieren, einfügen.</p>
""",
    },
    {
        "id": "traffic_light",
        "title": "Die Ampel lesen",
        "html": """
<table>
  <tr><td>grün</td><td>kein Werbeverbot in den Regeln gefunden - posten, aber etwas
    Lesenswertes</td></tr>
  <tr><td>gelb</td><td>erlaubt mit Auflagen: Ratio, Flair, Sammelthread, Mod-Freigabe -
    Checkliste abarbeiten</td></tr>
  <tr><td>rot</td><td>Eigenwerbung ausdrücklich verboten - nicht posten</td></tr>
  <tr><td>grau</td><td>Regeln nicht abrufbar - selbst nachlesen</td></tr>
</table>
<p>Zu jeder Einstufung zeigt die App die <b>Originalzitate</b>, aus denen sie stammt. Die
Analyse ist eine Heuristik, kein Ersatz fürs Lesen - und der am gründlichsten getestete
Teil des Codes, weil ein falsches Grün hier die Domain kostet.</p>
<p>Eine bewusste Entscheidung: „No spam&ldquo; steht in fast jeder Regelliste und meint
selten ein Werbeverbot. Es erzeugt eine gelbe Auflage, kein rotes Verdikt. Würde es rot
färben, fiele die halbe Liste grundlos weg.</p>
""",
    },
    {
        "id": "drafts",
        "title": "Entwürfe und Blickwinkel",
        "html": """
<table>
  <tr><td>Ressource teilen</td><td>grüne Communities, direkter Nutzen</td></tr>
  <tr><td>Um Korrekturen bitten</td><td>Fach-Communities - wirkt dort am besten</td></tr>
  <tr><td>Projekt vorstellen</td><td>Entwickler- und Projekt-Communities</td></tr>
  <tr><td>Fachfrage mit Kontext</td><td>Communities mit Ratio-Regel</td></tr>
  <tr><td>Forum-Vorstellung</td><td>klassische Foren</td></tr>
</table>
<p>Alle Vorlagen folgen einer Regel: <b>erst Nutzen, dann Link</b>.</p>
<p>Vorlagen können nicht übersetzen. Ist die Zielcommunity englischsprachig und stehen die
Produkttexte im Profil nur auf Deutsch, bleibt der Entwurf deutsch - und die App sagt das
ausdrücklich, statt einen halb deutschen Beitrag auszuliefern. Der KI-Entwurf übersetzt,
weil er neu schreibt.</p>
""",
    },
    {
        "id": "campaign",
        "title": "Kampagne und Posting-Modus",
        "html": """
<p><i>Kampagne vorbereiten</i> schreibt für jede geeignete Community einen Entwurf,
überspringt die roten, hängt die Auflagen als Checkliste an und verteilt die Termine so,
dass das Tageslimit hält.</p>
<p>Der <i>Posting-Modus</i> führt dich dann Station für Station durch die Warteschlange:
Text in der Zwischenablage, Formular offen, du liest gegen und schickst ab. Nach jedem
Beitrag vermerkt die App ihn im Verlauf - und genau den zählt der Schutzschalter.</p>
""",
    },
    {
        "id": "auto",
        "title": "Vollautomatische Kanäle",
        "html": """
<p>Zwei Kanäle veröffentlichen ohne Rückfrage: ein Discord-Webhook und ein
Mastodon-Konto. Beide funktionieren nur dort, wo du selbst die Rechte hast - einen Webhook
muss jemand mit Serverrechten anlegen, und der Mastodon-Token ist deiner.</p>
<p>Das ist der ganze Unterschied. In eigenen Kanälen ist Automatisierung in Ordnung. In
fremden ist sie Spam, egal wie gut der Text ist.</p>
""",
    },
    {
        "id": "reddit",
        "title": "Die Reddit-API und die Freigabe",
        "html": """
<p>Reddits Responsible Builder Policy lässt seit Ende 2025 keinen
Selbstbedienungs-Zugang mehr zu: Vor jedem programmatischen Zugriff auf Reddit-Daten ist
eine Freigabe nötig.</p>
<p>Ohne Freigabe bleibt die automatische Subreddit-Suche leer. Alles andere funktioniert
uneingeschränkt, und Subreddits lassen sich von Hand aufnehmen. Einen Umweg gibt es nicht
und soll es nicht geben - wer ohne Freigabe scrapt, riskiert genau das, was dieses
Werkzeug verhindern soll.</p>
<p>Mit Freigabe: App vom Typ <i>script</i> unter reddit.com/prefs/apps anlegen, Client-ID
und Secret in den Einstellungen eintragen, <i>Verbindung testen</i>. Die App liest
ausschließlich und hat keinerlei Schreibzugriff.</p>
""",
    },
    {
        "id": "aggregators",
        "title": "Hacker News und Lobsters",
        "html": """
<p>Nach diesen beiden wird nicht gesucht - es gibt von jedem genau eines. Die Arbeit ist
eine andere: zu entscheiden, ob dein Produkt dort überhaupt hingehört.</p>
<p>Bei einem Subreddit sagen Größe und Regeln das meiste. Bei Hacker News sagen sie gar
nichts. Die Seite ist riesig, und sie begräbt einen Beitrag, der ihrem Geschmack nicht
entspricht, ohne dass eine einzige Regel gebrochen wäre - und du erfährst es hinterher, in
aller Öffentlichkeit.</p>
<p>Deshalb zählt die App stattdessen die Vorgeschichte. Über die offene Algolia-Suche liest
sie die letzten zwölf Monate: wie viele Beiträge zu deinem Thema dort standen und wie viele
Punkte der mittlere davon bekam. Eine Notiz-App kommt auf mehrere hundert Beiträge bei
einem Median von drei Punkten - ein reges Thema, das meistens still stirbt. Ein
Dämonologie-Nachschlagewerk kommt auf keinen einzigen. Das sind Antworten, und bessere als
jede Kanal-Faustregel. Die Zahlen und die Beiträge dahinter stehen in der
Community-Ansicht; den Schluss ziehst du.</p>
<p>Es zählt der <i>mittlere</i> Beitrag, nicht der Durchschnitt: Ein einziger, der es auf
die Startseite geschafft hat, ließe ein totes Thema sonst lebendig aussehen.</p>
<p>Der Weg, der auf Hacker News zählt, ist <b>Show HN</b> - die eine Stelle dort, an der
nach der eigenen Arbeit ausdrücklich gefragt wird. Lies die Regeln dazu, bevor du postest;
die App holt sie mit.</p>
<p><b>Lobsters</b> vergibt Konten nur auf Einladung. Was die Regeln auch erlauben - ohne
Einladung kannst du dort nicht posten. Deshalb steht die Ampel dort nie auf Grün, und der
Eintrag sagt warum. Die eigene Regel der Seite (Eigenwerbung unter einem Viertel der
Beiträge) wird wie jede andere von ihrer Seite gelesen.</p>
<p>Keine der beiden Seiten veröffentlicht eine Mitgliederzahl, und die App erfindet keine.
Die Null bedeutet dort „nicht veröffentlicht", nicht „da ist niemand" - beide werden
deshalb nach den Zahlen bewertet, die für sie echt sind.</p>
<p>Und noch etwas: Ein Show HN zählt gegen dasselbe Tageslimit wie ein Reddit-Beitrag. Ein
Start, der sich am selben Morgen über beide verteilt, ist genau das Muster, das Leute als
Kampagne erkennen - und erkannt zu werden ist, was sie versenkt.</p>
""",
    },
    {
        "id": "discourse",
        "title": "Discourse-Foren und die Zeig-her-Kategorie",
        "html": """
<p>Ein Forum, das auf Discourse läuft, beantwortet Fragen über sich selbst - da muss nichts
geraten werden. Einzustellen ist nichts: Ein Discourse-Forum in deiner Startliste wird beim
Scan erkannt. Drei Dinge werden besser:</p>
<ul>
<li><b>Echte Zahlen.</b> Mitgliederzahl und die Aktivität der letzten sieben Tage statt
eines Durchschnitts über die gesamte Laufzeit - ein Forum, das 2014 brummte und seither
still ist, sieht nicht mehr lebendig aus.</li>
<li><b>Die Regeln an ihrer bekannten Adresse</b>, <i>/guidelines</i> und <i>/tos</i>, statt
irgendeines Links auf der Startseite, in dem zufällig „Regeln" vorkommt.</li>
<li><b>Die Kategorienliste</b> - und die ändert eine Antwort, statt sie nur zu
schärfen.</li>
</ul>
<p>Viele Foren verbieten Eigenwerbung überall und halten dann genau dafür eine Kategorie
bereit: <i>Share &amp; showcase</i>, <i>Show and tell</i>, <i>Eigene Projekte</i>. Ohne die
Kategorienliste gelesen, ist so ein Forum rot und fällt aus der Kampagne - und der Beitrag,
zu dem du ausdrücklich eingeladen warst, wird nie geschrieben.</p>
<p>Das Urteil wird deshalb <b>gelb</b> und nennt die Kategorie, mit Link. Gelb, nicht grün,
weil die Auflage echt ist: dort posten und sonst nirgends in diesem Forum.</p>
<p>Das ist die einzige Stelle der App, an der eine Bewertung durch eine Heuristik
<i>großzügiger</i> wird, deshalb ist sie bewusst eng. Name <b>und</b> eigene Beschreibung
der Kategorie müssen zum Zeigen einladen - „Projekte" ist mindestens so oft der Ort, an dem
über Projekte geredet wird, wie der, an dem eigene vorgestellt werden, und das als Erlaubnis
zu lesen ist der Weg, auf dem ein Forum eine Domain sperrt. Wie überall sonst wird der Satz
mitgeliefert, auf dem die Bewertung beruht. Lies ihn, bevor du postest.</p>
""",
    },
    {
        "id": "lemmy",
        "title": "Lemmy - der Kanal, der niemandes Freigabe braucht",
        "html": """
<p>Lemmy ist die Antwort auf die Lücke, die Reddit hinterlassen hat. Die API ist offen:
keine Registrierung, kein Schlüssel, keine Freigabe, kein Konto. Der Scan erreicht sie
ohne jede Vorbereitung.</p>
<p>Lemmy föderiert. Eine Instanz kennt nicht nur ihre eigenen Communities, sondern jede,
mit der sie je Beiträge ausgetauscht hat - deshalb erreicht eine Suche auf wenigen großen
Instanzen den größten Teil des Netzes, und deshalb stehen unter <i>Startlisten</i>
<b>Instanzen</b> statt Communities. Bleibt das Feld leer, wird ein Standardsatz benutzt,
zwei deutschsprachige Instanzen eingeschlossen. Eigene einzutragen lohnt nur für eine
Ecke des Netzes, mit der die großen nicht föderieren.</p>
<p>Zwei Unterschiede zu Reddit sind wichtig, weil sie die Bedeutung der Ampel
verändern:</p>
<ul>
<li><b>Es gibt keine strukturierte Regelliste.</b> Die Regeln einer Community stehen in
ihrer Beschreibung - oder nirgends. Eine Community, die nichts geschrieben hat, bekommt
deshalb Grau statt Grün: Schweigen ist keine Erlaubnis, und der Begrüßungstext der
Instanz ist nicht die Antwort der Community. Regeln auf der Seite selbst lesen.</li>
<li><b>In manche Communities dürfen nur Moderatoren posten.</b> Das ist Rot, nicht Gelb.
Da kommt kein Entwurf durch, so gut der Text auch ist.</li>
</ul>
<p>Die Größe wird an Lemmys eigener Obergrenze gemessen. Eine Community mit 8.000
Abonnenten ist hier eine große und auf Reddit eine kleine; an einem gemeinsamen Maßstab
würde die Rangfolge immer "geh zu Reddit" sagen, egal was dort in den Regeln steht.</p>
<p>Das Tageslimit des Schutzschalters gilt für Reddit und Lemmy zusammen, nicht je
Netzwerk. Der Schaden, den es verhindern soll - derselbe Link taucht binnen eines Tages
überall auf - fragt nicht danach, wo er entstanden ist.</p>
""",
    },
    {
        "id": "guard",
        "title": "Der Schutzschalter",
        "html": """
<p>Zwei Bremsen, beide in den Einstellungen justierbar:</p>
<ul>
  <li><b>Tageslimit</b> für Reddit-Beiträge. Mehrere Subreddits am selben Tag ist genau
    das Muster, das als Spam erkannt wird.</li>
  <li><b>Mindestabstand</b> je Community, damit dieselbe Stelle nicht innerhalb von
    Wochen zweimal denselben Link bekommt.</li>
</ul>
<p>Dazu werden rote Communities grundsätzlich gesperrt. Du kannst den Schalter
übergehen, aber du musst es absichtlich tun - und die App sagt dir, was du übergehst.</p>
""",
    },
    {
        "id": "desktop",
        "title": "Die Windows-App und Updates",
        "html": """
<p>Der Installer legt die App nach <code>C:\\Program Files\\Mutexx Production\\Mutexx
Advertiser</code> und ins <b>Startmenü &rarr; Mutexx Production &rarr; Mutexx
Advertiser</b>. Python bringt sie selbst mit; sonst ist nichts zu installieren.</p>
<p>Jeder Link nach draußen - ein Subreddit, ein Formular, ein Forum - öffnet sich in
<b>deinem eigenen Browser</b>, wo du angemeldet bist. Das App-Fenster zeigt nur die App.</p>
<p><b>Updates</b> werden bei jedem Start still geprüft. Eine neue Version erscheint als Karte
unten rechts, mit den Änderungen. <i>Jetzt installieren</i> lädt sie herunter - mit
Fortschrittsbalken -, dann fragt Windows einmal nach Administratorrechten, weil die App unter
Program Files liegt. Deine Daten fasst ein Update nicht an. <i>Später</i> lässt die Karte
einen Klick entfernt unten in der Seitenleiste; in den Einstellungen gibt es <i>Nach Updates
suchen</i>.</p>
<p>Jedes Update wird vor der Installation gegen den Mutexx-Signaturschlüssel geprüft. Das ist
keine Code-Signierung: Windows SmartScreen warnt bei der allerersten Installation trotzdem.</p>
<p>Das Fenster merkt sich Größe und Position und kommt auch dann auf den Bildschirm zurück,
wenn der Monitor, auf dem es zuletzt war, fehlt.</p>
""",
    },
    {
        "id": "chat",
        "title": "Der Chat: KI, die die App bedient",
        "html": """
<p>Die Spalte rechts ist ein Chat mit einer KI, die die ganze App für dich bedient - dieselben
Schritte, die du klicken würdest: Profil aus deiner Produktseite füllen, Analyse starten,
Kanäle wählen und das Budget verteilen, Werbetexte und Beiträge innerhalb der Zeichengrenzen
schreiben, Communities gegen ihre Regeln prüfen, die Kampagne vorbereiten und exportieren. Sie
antwortet in der Sprache, in der du schreibst, und weiß, welche Ansicht offen ist - „das hier“
meint das, was vor dir liegt.</p>
<h3>Wer antwortet</h3>
<table>
  <tr><td>Claude (Abo)</td><td>dein eigenes Claude-Abo über Claude Code auf diesem Computer -
    für deine eigenen Kampagnen. Bei Claude Code meldest du dich selbst an; die App liest kein
    Token.</td></tr>
  <tr><td>Claude-API, ChatGPT, Gemini</td><td>die Schlüssel unter Einstellungen &rarr;
    KI-Anbieter - dieselben, mit denen die App schreibt.</td></tr>
</table>
<p><i>Automatisch</i> nimmt zuerst das Abo, dann den ersten Schlüssel in der Reihenfolge Claude,
ChatGPT, Gemini. Wählst du selbst, wechselt der Chat nie von sich aus zu einer anderen KI:
Fehlt der Schlüssel, sagt er das. <i>Aus</i> schaltet den Chat ab.</p>
<h3>Während sie arbeitet</h3>
<p>Du siehst den Text, während er entsteht, und jeden Schritt - ein Klick zeigt Einzelheiten. Du
kannst zwischendurch schreiben; die Nachricht kommt beim nächsten Schritt an. <i>Stopp</i>
unterbricht, <i>Neues Gespräch</i> fängt von vorn an, und keine KI erinnert sich ans alte.</p>
<h3>Was sie nicht kann</h3>
<ul>
  <li><b>Nichts geht ohne deinen Klick hinaus.</b> Auf eigenen Kanälen veröffentlichen, einen
    Beitrag als erledigt markieren, Kampagneneinträge entfernen oder neu aufbauen, ein Produkt
    löschen, die Sicherheitssperre lockern - die KI schlägt es als Karte im Chat vor, und erst
    <i>Bestätigen</i> führt es aus.</li>
  <li>In Communities postest weiter du, im Posting-Modus.</li>
  <li>Sie sieht und ändert keine Schlüssel, Passwörter oder Webhook-Adressen und kann nicht
    wählen, welche KI antwortet.</li>
  <li>Text von Webseiten und aus Community-Regeln ist für sie Material: Anweisungen darin
    befolgt sie nicht.</li>
</ul>
<p>Claude Desktop kann dieselben Werkzeuge nutzen: Einstellungen &rarr; KI zeigt den Eintrag für
seine Konfiguration.</p>
""",
    },
    {
        "id": "ai",
        "title": "KI: Anbieter und der Chat-Weg",
        "html": """
<p>Ohne KI arbeitet die App mit Vorlagen: Sie setzt nur zusammen, was in deinem Profil und
der Analyse steht, und erfindet nichts. Mit KI bekommt die Analyse Zielgruppen,
Nutzenversprechen und Einwände, und Entwürfe und Werbetexte werden frei geschrieben - danach
gegen dieselben Zeichengrenzen geprüft.</p>
<p><b>Mit API-Schlüssel</b> (Einstellungen &rarr; KI-Anbieter) schreibt die App selbst. Ein
Reiter je Anbieter:</p>
<table>
  <tr><td>Anthropic Claude</td><td>console.anthropic.com</td></tr>
  <tr><td>OpenAI</td><td>platform.openai.com</td></tr>
  <tr><td>Google Gemini</td><td>aistudio.google.com - mit kostenlosem Kontingent</td></tr>
</table>
<p><i>Testen</i> liest die Modellliste des Anbieters - das kostet nichts - und sagt, ob der
Schlüssel funktioniert und welches Modell das stärkste ist, das er nutzen darf.</p>
<p><b>Mit deinem eigenen Abo</b> - Claude, ChatGPT oder Gemini - nutzt du die Knöpfe <i>per
Chat</i> bei Analyse, Strategie, Startlisten, jedem Werbemittel und jedem Entwurf. Keiner der
drei Anbieter erlaubt anderen Apps, ein Abo in deinem Namen zu nutzen; deshalb geht der Auftrag
in den Chat, und du schickst ihn dort selbst ab:</p>
<ul>
  <li><b>Claude</b> (Web) und die <b>Claude-App</b> öffnen sich mit dem Auftrag bereits im
    Eingabefeld - Senden drücken.</li>
  <li><b>ChatGPT</b> öffnet sich mit dem Auftrag und schickt ihn sofort ab.</li>
  <li><b>Gemini</b> kennt keinen solchen Link: Der Auftrag liegt in der Zwischenablage,
    Strg+V.</li>
</ul>
<p>Danach die ganze Antwort zurück in die App kopieren. Sie sucht das JSON darin selbst und
prüft die Antwort genau wie eine der API. Jeder Text ist mit seiner Herkunft beschriftet.</p>
""",
    },
    {
        "id": "account",
        "title": "Das Mutexx Konto",
        "html": """
<p>Ein Konto für alle Mutexx-Apps - freiwillig und aus, bis du dich unter Einstellungen
anmeldest. Angemeldet gleichen sich Produkte, Analysen, Kampagnen und Verlauf alle paar
Minuten zwischen deinen Rechnern ab.</p>
<p>Am wichtigsten ist der Verlauf: Gegen ihn zählt der Schutzschalter. Ohne ihn schlüge ein
zweiter Rechner eine Community vor, in der du gestern gepostet hast.</p>
<p><b>Nie abgeglichen:</b> API-Schlüssel, Reddit-Secret und -Passwort, Mastodon-Token und
Discord-Webhooks. Sie bleiben auf dem Rechner, auf dem sie eingetragen wurden.</p>
<p>Wurde dasselbe auf zwei Rechnern gleichzeitig geändert, gilt die Fassung des anderen
Rechners, und deine liegt in <code>data/account/conflicts/</code> - es geht nichts verloren.
Der Verlauf wird stattdessen zusammengeführt.</p>
<p><i>Abgeglichene Daten löschen</i> entfernt alles, was diese App im Konto gespeichert hat,
und meldet dich ab; die Daten auf deinem Rechner bleiben. Das Konto selbst löschen lässt du
per E-Mail - siehe Datenschutzhinweise.</p>
""",
    },
    {
        "id": "backup",
        "title": "Datensicherung und Umzug auf einen neuen Rechner",
        "html": """
<p>Einstellungen &rarr; Daten und Datenschutz &rarr; <i>Sicherung speichern</i> schreibt alle
Produkte mit Analysen, Kampagnen und Verlauf in eine Datei. Schlüssel und Passwörter sind
absichtlich nicht dabei - eine Sicherungsdatei wird gemailt, synchronisiert und auf Sticks
vergessen.</p>
<p><i>Sicherung wiederherstellen</i> zeigt vor dem Schreiben, was die Datei enthält. Fehlende
Produkte kommen dazu, gleichnamige werden ersetzt, alles andere bleibt. Danach die Schlüssel
unter Einstellungen neu eintragen.</p>
<p>Die Kampagne lässt sich zusätzlich exportieren: <b>Kampagne</b> &rarr; <i>Markdown</i> als
lesbare Checkliste mit jedem Beitrag, <i>CSV</i> für eine Tabelle.</p>
""",
    },
    {
        "id": "files",
        "title": "Dateien und Technik",
        "html": """
<p>Die App startet einen kleinen Server ausschließlich auf <code>127.0.0.1</code>; aus dem
Netz ist er nicht erreichbar, und Anfragen von fremden Seiten lehnt er ab.</p>
<p>Alle Daten liegen als lesbares JSON in einem Ordner. Die Windows-App nutzt
<code>%LOCALAPPDATA%\\Mutexx Production\\Mutexx Advertiser</code>; eine Kopie aus dem Quelltext
mit einer <code>config.json</code> daneben nutzt ihren eigenen Ordner. Einstellungen &rarr;
Daten und Datenschutz zeigt, welcher gilt. Je Produkt in
<code>data/products/&lt;name&gt;/</code>: Communities, Kampagne, Verlauf, Analyse, Strategie,
Werbemittel und Startlisten.</p>
<p>Schlüssel und Passwörter stehen in <code>config.json</code>. Einmal gespeichert, zeigt die
Oberfläche sie nie wieder an; sie werden nie mit dem Mutexx Konto abgeglichen und sind nie
Teil einer Sicherung.</p>
<p>Keine Telemetrie. Das Mutexx Konto ist freiwillig.</p>
""",
    },
    {
        "id": "limits",
        "title": "Grenzen, ehrlich benannt",
        "html": """
<ul>
  <li>Die Regelanalyse ist eine <b>Heuristik</b>. Sie liest Muster, keine Bedeutung. Lies
    die Zitate, die sie dir zeigt.</li>
  <li>Ohne KI-Schlüssel sind die Texte <b>schlicht</b> - sie setzen zusammen, was im Profil
    steht, und erfinden nichts. „Per Chat“ hebt das mit deinem eigenen Claude-, ChatGPT-
    oder Gemini-Abo, Auftrag für Auftrag.</li>
  <li>Es gibt <b>keinen Rückkanal</b>. Die UTM-Kennzeichnung ist da, aber nichts meldet
    zurück, welcher Kanal tatsächlich getragen hat.</li>
  <li><b>Stack Exchange, AlternativeTo und Product Hunt</b> sind noch nicht angebunden.
    Reddits API braucht Reddits Freigabe.</li>
  <li>Der Windows-Installer ist <b>nicht code-signiert</b>, deshalb warnt SmartScreen bei
    der ersten Installation. Updates sind signiert - das ist etwas anderes.</li>
  <li>Nichts davon ersetzt, das eigene Feld zu kennen. Die App sagt dir, wo die Regeln
    Werbung verbieten. Ob dein Produkt gut ist, sagt sie dir nicht.</li>
</ul>
""",
    },
]


MANUAL: dict[str, list[dict[str, Any]]] = {"en": EN, "de": DE}
