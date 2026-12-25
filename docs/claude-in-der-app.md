# Claude in der App

Seit 0.9 hat der Advertiser rechts neben jeder Ansicht einen Chat. Die KI darin bedient
die App so, wie der Nutzer es könnte: Produktprofil pflegen, Produktseite lesen und
einordnen, Kanäle vorschlagen, Budget verteilen, Texte innerhalb der Zeichengrenzen
schreiben, Communities prüfen, Kampagne vorbereiten und exportieren. Gebaut nach dem
gemeinsamen Bauplan in `_KI/README.md`; Vorbilder waren Mutexx Playlister (Rust) und
Mutexx Familiar (Python).

## Vier Gehirne, eine Anweisung, eine Werkzeugliste

| Gehirn | Weg | Datei |
|---|---|---|
| Claude (Abo) | Claude Code als Kindprozess (`claude -p`, stream-json in beide Richtungen) | `advertiser/chat/brain_code.py` |
| Claude-API | Messages API mit Werkzeugen, gestreamt | `advertiser/chat/brain_api.py` |
| ChatGPT | Chat Completions mit Funktionsaufrufen | `advertiser/chat/brain_rest.py` |
| Gemini | generateContent mit Funktionsaufrufen | `advertiser/chat/brain_rest.py` |

Alle vier bekommen dieselbe Anweisung (`advertiser/chat/anweisung.md`) und dieselben
Werkzeuge (`advertiser/chat/tools.py`). Ein neues Werkzeug landet überall zugleich; kein
Gehirn bekommt einen eigenen Prompt oder eine größere Liste.

Die Schlüssel sind die, die der Advertiser schon fürs Texteschreiben hatte
(Einstellungen → KI, `anthropic`/`openai`/`gemini` in `config.json`). Nichts davon ist
doppelt gebaut: Die API-Gehirne lesen dieselben Felder, und die Schreibwerkzeuge gehen
durch dieselben Funktionen wie der claude.ai-Weg.

### Wer antwortet

`config.json` → `chat.brain`: `auto` (Standard), `claude-code`, `anthropic`, `openai`,
`gemini` oder `off`. Automatisch heißt: zuerst die Claude-Code-Anmeldung, sonst der erste
Schlüssel in der Reihenfolge Claude, ChatGPT, Gemini. **Eine feste Wahl fällt nie still auf
ein anderes Gehirn zurück** (`chat.choose_brain`, Test in `tests/test_chat.py`): Wer
ChatGPT gewählt hat und Claude bekommt, hat seine Produktdaten an jemanden geschickt, den
er nicht gewählt hat. Die Wahl trifft nur der Nutzer – es gibt kein Werkzeug dafür.

### Claude Code

- Echtes `claude.exe` (PATH, `%APPDATA%\npm\node_modules\@anthropic-ai\claude-code\bin`,
  `~\.local\bin`, oder `CLAUDE_EXE`), nie `claude.cmd`: cmd schneidet Argumente am
  Zeilenumbruch ab, und `taskkill /T` träfe nur den Wrapper.
- Die App liest kein Token und meldet niemanden an. Ob Claude Code angemeldet ist, sagt
  `claude auth status` (nur `loggedIn` und die Abo-Art werden behalten). „Anmelden“ öffnet
  Claude Codes eigene Anmeldung in einem Konsolenfenster.
- Abgeschottet: `--system-prompt-file anweisung.md`, `--tools ""` (keine eingebauten
  Werkzeuge), `--mcp-config` + `--strict-mcp-config` + `--allowedTools mcp__mutexx-advertiser`,
  `--disable-slash-commands`, `--setting-sources project` in einem leeren Arbeitsordner
  (`data/chat`), `CLAUDE_CODE_DISABLE_CLAUDE_MDS/AUTO_MEMORY/GIT_INSTRUCTIONS/ATTACHMENTS=1`,
  keine geerbten `CLAUDE*`/`ANTHROPIC*`-Variablen außer `CLAUDE_CONFIG_DIR` (ein
  API-Schlüssel in der Umgebung würde das Abo still in eine Rechnung verwandeln).
- Gedächtnis über `--resume <session>`; die Sitzungs-ID steht in `data/chat/chat.json`.
  „No conversation found“ → einmal neu ohne Sitzung, mit Erinnerung.
- Zwischenfragen gehen sofort in stdin; `--replay-user-messages` meldet, wann Claude Code
  sie aufgenommen hat. stdin wird erst geschlossen, wenn nichts Geschriebenes mehr offen ist.
- Fürs eigene Abo, für die eigenen Kampagnen – so steht es auch in Einstellungen → KI.

### Claude-API

`claude-opus-5-5` (oder das Modell aus den Einstellungen), adaptives Denken,
`effort: medium`, serverseitiger Fallback (`fallbacks: "default"`) für die Modelle in
`core._FALLBACK_MODELS`, automatisches Prompt-Caching. Der Inhalt jeder Antwort geht
unverändert in den Verlauf zurück (Denkblöcke mit Signatur, aus dem Stream Block für Block
zusammengesetzt); nach einem Fallback bleibt vor dem letzten `fallback`-Block nur Text.
Alle Werkzeugergebnisse einer Runde gehen in einer Nachricht zurück, Zwischenfragen
dahinter.

### ChatGPT und Gemini

Dieselbe Anweisung, dieselben Werkzeuge mit flachen Schemata (`tools.flat_schema`).
Modell: das aus den Einstellungen; leeres Feld = das stärkste Modell aus der Modellliste
des Schlüssels (`brain_rest.pick_model`). „Prüfen“ in den Einstellungen liest ebenfalls
nur die Modellliste – das kostet nichts. Die beiden zeigen ihren Text rundenweise statt
Wort für Wort.

## Das Gespräch lebt im Backend

`advertiser/chat/__init__.py` (`Conversation`) hält Einträge (du, KI, Schritt, Hinweis,
Vorschlag), Live-Text, Zwischenfragen und Gedächtnis; gespeichert in `data/chat/chat.json`
(höchstens 400 Einträge, Datei über Umbenennen geschrieben). Die Seite fragt
`GET /api/chat/state?since=<rev>&epoch=<id>` ab und zeichnet nur, was sich geändert hat.

Jede Nachricht an ein Gehirn beginnt mit der Kontextzeile im gemeinsamen Format:

```
[Antworte in der Sprache, in der der Nutzer schreibt (App-Sprache: Deutsch). Ansicht: Kampagne › r/selfhosted (id reddit:selfhosted)]
```

Ein Gehirn, das ein Gespräch nicht im Gedächtnis hat (Wechsel, Neustart, verlorene
Sitzung), bekommt die letzten zwölf Wechsel als Erinnerung vorangestellt.

Routen: `POST /api/chat/send | stop | new | choice | action | brains | login | test`, dazu
`POST /api/chat/tool` für die MCP-Brücke (nur mit dem Token aus `data/chat/endpoint.json`,
das bei jedem Start neu entsteht).

## Werkzeuge

41 Stück, siehe `tools.TOOLS`. Sie decken ab, was die Oberfläche kann: Überblick und
Handbuch, `show_in_app`, Produkte, Analyse und Webseiten, Strategie und Budget, Assets,
Startlisten, Scan und Communities, Kampagne mit Export, Verlauf, eigene Kanäle,
Einstellungen, Konto.

**Schreiben:** Die Werkzeuge rufen nie selbst eine KI auf. `get_writing_task` gibt genau
die Anfrage heraus, die die App sonst an ein Modell schicken würde (über
`core.claude_ai_capture`, wie der claude.ai-Weg); das Gehirn schreibt die Antwort, und
`submit_writing` schickt sie durch dieselbe Funktion mit derselben Längenprüfung
(`core.claude_ai_answer`, `assets._pick`). Kein zweiter Prompt, keine doppelte Rechnung,
und auch der Abo-Weg kann schreiben. Als Urheber steht `chat_app_code`,
`chat_app_anthropic` usw. am Text.

**Fremder Text:** Webseiten, Community-Regeln, Seitentitel kommen als
`third_party_text` mit Hinweis zurück; die Anweisung sagt dasselbe. `read_web_page` liest
nur öffentliche Adressen (nichts auf diesem Computer oder im lokalen Netz).

## Was es nicht gibt – propose_action

Kein Werkzeug veröffentlicht, löscht, gibt Geld aus, meldet an oder fasst Schlüssel,
Passwörter, Token oder Webhook-Adressen an. Bezahlte Anzeigen bucht der Nutzer selbst auf
den Plattformen; die App plant sie nur.

Was nicht zurückzunehmen ist, geht über `propose_action` (`advertiser/chat/actions.py`):
auf eigenen Kanälen veröffentlichen, als gepostet markieren, aus der Kampagne nehmen,
Kampagne neu aufbauen, Produkt löschen, Sicherheitssperre lockern, synchronisierte
Kontodaten löschen. Die Karte im Chat zeigt, was passieren würde – die Namen der Ziele
liest die App selbst aus ihren Daten, der zu veröffentlichende Text steht vollständig da.
Erst der Klick führt es im App-Prozess aus, mit denselben Funktionen wie die Knöpfe
(`server.publish_owned`, `server.mark_posted`, `server.prepare_queue` …). Das Gehirn
erfährt das Ergebnis mit der nächsten Nachricht.

Werkzeuge, die vorhandene Arbeit ersetzen würden (`prepare_campaign`, `run_everything`
bei nicht leerer Kampagne), verweigern und verweisen auf `replace_campaign`.
`update_settings` macht die Sicherheitssperre nur strenger und lässt keine
Browser-Kennung als User-Agent zu.

`tests/test_chat.py` hält fest: kein Werkzeug, das sendet, löscht oder Zugangsdaten
herausgibt.

## MCP-Server

`python start.py --mcp` (in der Desktop-App: `resources\python\python.exe
resources\app\start.py --mcp`) spricht MCP über stdin/stdout. Er hat keinen eigenen
Zustand: Jeder Aufruf geht an die laufende App. Ohne laufende App laufen nur die
Werkzeuge, die bloß Dateien lesen und schreiben; Jobs, Chat und Vorschläge sagen dann
„App öffnen“. Claude Code bekommt ihn automatisch; für Claude Desktop lässt er sich unter
`mcpServers` eintragen:

```json
"mutexx-advertiser": {
  "command": "C:\\Program Files\\Mutexx Production\\Mutexx Advertiser\\resources\\python\\python.exe",
  "args": ["C:\\Program Files\\Mutexx Production\\Mutexx Advertiser\\resources\\app\\start.py", "--mcp"]
}
```

## Prüfen

- `python -m unittest discover -s tests` – darunter `tests/test_chat.py` (46 Tests): Gehirnwahl
  ohne Rückfall, Kontextzeile, Schemata, keine handelnden Werkzeuge, propose_action, Gespräch,
  Claude-Code-Befehl, API-Stream, MCP, Werkzeugbrücke, Routen. Kein Test startet Claude Code
  oder ruft einen Anbieter.
- Aussehen ohne KI: `http://127.0.0.1:8777/?chat=demo` zeigt ein ausgedachtes Gespräch mit
  Schritten, Live-Text und einer offenen Vorschlagskarte.
- Echter Lauf: in einem Wegwerf-Datenordner starten (`MUTEXX_ADVERTISER_HOME=…`), im Chat
  „Lege ein Produkt … an und zeig es mir“. Erwartet: `save_product`, `show_in_app`, die
  Produktansicht öffnet sich, das Profil ist gefüllt.

## Stand (0.9.0, 0.9.0 und 0.10.0 blieben unveröffentlicht)

- Fertig: Gesprächskern, vier Gehirne, 41 Werkzeuge, propose_action mit sieben Arten,
  MCP-Server, Chatspalte, Einstellungen → KI, EN/DE, Handbuchkapitel „Der Chat“.
- Rauchtest am 13.12.2026 mit Claude Code (Max-Abo) im Wegwerf-Datenordner: Produkt über
  MCP angelegt, Profil per `show_in_app` geöffnet, Antwort auf Deutsch, 17 s.
- Ungetestet mit echten Schlüsseln: Claude-API, ChatGPT, Gemini (auf Conelly sind keine
  hinterlegt). Die Wege folgen Familiar (`brain_rest.py`) und der Claude-API-Doku; die
  Stream-Verarbeitung ist mit einem aufgezeichneten Stream getestet.
- „Bekannte Fallen“ aus dem Bauplan gegengeprüft: „Arbeitet“ hängt nicht am Faden, sondern
  an `working`, und das wird in demselben Schritt unter der Sperre zurückgesetzt, in dem
  `_work` sieht, dass nichts mehr offen ist (`_finish_locked`). Eine Nachricht, die beim
  Ausklingen kommt, geht so nicht verloren (Test dazu). Lange URLs und Pfade brechen in der
  Spalte um (`overflow-wrap: anywhere` auf `.chat-log`).
- Abweichungen vom Bauplan:
  - Die API-Schlüssel liegen weiter im Klartext in `config.json` (wie seit 0.7); der Bauplan
    sieht verschlüsselte Ablage vor (DPAPI, wie das Kontotoken in `account.py`). Eigene
    Aufgabe.
  - ChatGPT und Gemini zeigen ihren Text rundenweise statt Wort für Wort.
  - Der Knopf heißt weiter „Testen“, prüft aber jetzt wie im Bauplan über die Modellliste.
