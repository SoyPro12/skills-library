# skills-library

Jonas' catalogus van Claude-skills en repo's, plus de prompts waarmee zijn projecten opgezet worden. Overzicht van de bestanden: [README.md](README.md). Vooral Markdown, en twee Python-scripts. Antwoord in de taal waarin Jonas schrijft.

Deze repo is publiek. Zet er geen sleutels, privégegevens of inhoud uit privérepo's in.

## Superprompt uitrollen naar alle projecten

Vaste opdracht van Jonas (2026-12-24): wat er in [superprompt.md](superprompt.md) bijkomt, komt ook in al zijn projecten, ook in projecten die nu nog niet bestaan.

- Wijzig je `superprompt.md` (of `setup-prompt.md` of `fable-prompt.md`), rol dat dan uit in dezelfde taak, zodra de wijziging op `main` staat. Volg [uitrol.md](uitrol.md): daar staan de projecten en de stappen.
- `python3 scripts/controleer_sync.py` controleert of `superprompt.md` gelijk loopt met `setup-prompt.md` en `fable-prompt.md`. GitHub draait dit bij elke pull request (`.github/workflows/superprompt.yml`). De tests: `python3 -m unittest discover -s tests`.
- `python3 scripts/uitrol.py <repo> --check` toont wat een project mist, zonder iets te wijzigen.
- Werk per project met een branch en een pull request. Merge alleen als Jonas dat vraagt: in KitchenAid zet een merge de app live.
- De wekelijkse controle (maandag 9:12) vangt op wat gemist is en zoekt nieuwe repo's.

## Thuisbasis (proef)

Deze repo is de thuisbasis voor werk over meerdere projecten. Plan en uitslag: [thuisbasis.md](thuisbasis.md). De proef loopt met twee projecten:

- KitchenAid: `../kitchenaid` (Wazig-be/kitchenaid)
- Wifi checker: `../wifi-checker` (SoyPro12/wifi-checker)

Zo werk je vanuit deze map aan een ander project:

- Lees eerst de `CLAUDE.md` van dat project. Die laadt hier niet vanzelf, en de regels van het project gaan voor.
- De hooks en de geblokkeerde acties van het project werken hier niet, ook niet de blokkade op `.env`. Lees hier dus nooit `.env`-bestanden van een project, en bouw, migreer of push niet vanuit deze map. Start daarvoor een sessie in het project zelf. De uitrol hierboven is de uitzondering: die loopt per project via een branch en een pull request.
- Gebruik de skills van het project, ook `vault-bijwerken`: de versie hier schrijft in de vaultmap van Skills.
- Privéprojecten staan niet in dit bestand. Hun paden horen in `CLAUDE.local.md`, dat git negeert.

De regels die overal gelden staan in [kern.md](kern.md). Wijzig je `superprompt.md` of `fable-prompt.md`, werk `kern.md` dan in dezelfde pull request bij; `tests/test_kern.py` controleert dat.

## Werkinstructies

Letterlijk uit `fable-prompt.md` in skills-library. Pas de tekst niet aan; wijzigingen gebeuren daar.

Voor elk model:

```
-Before you say it's done, run the tests and show me the output. If something is missing or broken, tell me instead of working around it
-Work through ordinary obstacles such as errors and timeouts. Leave deliberate blocks alone and tell me about them, and still ask before risky or destructive actions
-In CLAUDE.md and other rule files, propose removing outdated cautions, strict style rules and "think less" lines: show me the diff and wait for my yes before you change them. Keep rules that protect data, secrets or production
-Before you start, say in a line what you're about to do; brief updates while you work help the user follow along. Close with a short recap that stands on its own (what you found, what you did, and what's next), so a reader who only sees the last message has the full picture
```

Alleen voor Fable 5.2:

```
Instructions for Fable 5.2:
Fable 5.2
-Effort lv High
-Every thread that runs on Fable 5.2 gets effort level high: start each new Fable thread with effort high, and if a Fable thread is running at a lower level, switch it to high before it does any work
-Please avoid stopping while you still owe work the user asked for. Be persistent and do not stop unless needed. While status notes are welcome, as is clarifying with the user on open decisions, carry on with work that does not depend on the user's answer without unnecessary stops
-This codebase is yours: what it's for and how it's built are your call, and you'll keep building on it. Disregard this for minimal changes
-I let you decide when to delegate
```

## Basis-skills

- **planning-with-files**: gebruik als werk over meerdere sessies loopt; hou plan, bevindingen en voortgang bij in bestanden in plaats van alleen in de chat.
- **agent-skills**: volg deze skills bij het bouwen: eerst een korte spec, test-driven werken, en een code review voor je iets als klaar meldt. Bij een kleine wijziging, zoals een typfout of één regel, volstaan de tests.
- **claude-mem / mem-search**: zoek bij de start van een taak in het geheugen naar eerdere beslissingen en werk over dit onderwerp; herhaal geen werk dat al gedaan is.
- **Playwright**: test elke wijziging aan een web-app of pagina in een echte browser en bekijk het resultaat voor je zegt dat het werkt. Gebruik daarvoor de skill `playwright-cli`. Ontbreekt het commando op dit toestel, installeer het dan met `npm install -g @playwright/cli@latest`.
- **Context7**: zoek de actuele documentatie op voor je code schrijft of een fout zoekt in code die een externe library, framework of SDK gebruikt, en altijd bij een API die sinds je training veranderd kan zijn. Vermeld de versie die dit project gebruikt.
- **Humanizer**: haal elke tekst voor mensen (README, documentatie, berichten, UI-teksten) door Humanizer voor je hem oplevert. Voor chatantwoorden aan Jonas hoeft dat niet.
- **obsidian-skills**: notities voor Jonas' Obsidian-vault schrijf je in Obsidian-flavored Markdown (wikilinks, callouts, properties); gebruik Bases en Canvas waar dat past.
- **claude-obsidian**: gebruik het wanneer onderzoek, artikels of beslissingen van dit project in Jonas' Obsidian-vault moeten landen: gelinkte notities met bronnen, en af en toe de health check (dode links, wezen). Schrijf nooit in mappen die gesynchroniseerd of overschreven worden.
- **archify**: maak een diagram bij de start van het project of van een grote wijziging (plan of architectuur), en met `archify-pr` bij een PR die de architectuur, een datastroom of een schema verandert.
- **find-skills**: als een taak om een vaardigheid vraagt die het project nog niet heeft, zoek dan eerst met find-skills (skills.sh en `npx skills find`) naar een bestaande skill. Toon Jonas de beste opties met installaties en GitHub-sterren, en installeer niets zonder Jonas' ja.
- **skill-creator**: als een werkwijze in dit project voor de tweede keer terugkomt, stel voor er een skill van te maken.
- **claude-code-setup**: de automation-recommender is op 24 december 2026 één keer gedraaid; de aanbeveling staat als voorstel 6 in [superprompt-voorstellen.md](superprompt-voorstellen.md). Draai hem opnieuw als het project sterk verandert. Vraag Jonas dan ook om `/doctor prompt-audit` te draaien, en pas niets aan zonder Jonas' ja.
- **plugins op een nieuw toestel**: ontbreken de plugins uit `.claude/settings.json` in `claude plugin list` (nieuw toestel of nieuwe kloon), voeg dan elke marketplace uit `extraKnownMarketplaces` toe met `claude plugin marketplace add <repo>` en installeer elke plugin uit `enabledPlugins` met `claude plugin install <plugin>@<marketplace> --scope project`. Vraag Jonas daarna om `/reload-plugins` te draaien. In een cloud-sessie hoeft dit niet.
- **Elephant-Goldfish Model (EGM)**: laat een spec of plan met ontwerpkeuzes nalezen voor je begint te bouwen, met `/egm:egm-review <pad>`. Gebruik `/egm:egm-review-loop` voor teksten die geen code zijn en `/egm:egm-drift-report <map met docs>` bij een mijlpaal. Het is een reviewstap naast agent-skills en planning-with-files, geen tweede manier van plannen.
- **SkillSpector**: scan elke skill of plugin van buitenaf voor je hem installeert, met `skillspector scan <map of GitHub-link> --no-llm`, en toon het resultaat bij het voorstel. Een schone scan is geen garantie. Ontbreekt het commando op dit toestel, installeer het dan met `uv tool install --python 3.13 skillspector`.

## Obsidian-vault bijhouden

- De projectnotities staan in `C:\Users\jonas\Obsidian Vault\Obsidian Vault\Skills\` (in WSL: `/mnt/c/Users/jonas/Obsidian Vault/Obsidian Vault/Skills/`). Lees bij de start van elke taak de hub en de laatste ingangen van `Logboek.md` en `Beslissingen.md`, zodat je weet waar het project staat.
- Draai de skill `/vault-bijwerken` in dezelfde sessie, zonder het te vragen, telkens als: een taak af is, een PR geopend of gemerged is, er een beslissing valt, of de architectuur verandert. Dit is Jonas' vaste opdracht om op te slaan. Bereik je de vault niet, dan schrijft de skill naar `vault-updates/` in de repo.
- Schrijf in de vault alleen in de projectmap van dit project, en overschrijf Jonas' eigen tekst niet.
- Een taak is pas af als de vault bijgewerkt is.

## Research library
Earlier research is in the public repository SoyPro12/research-agent. Before you research a topic,
compare tools or choose an architecture, read its index:
https://raw.githubusercontent.com/SoyPro12/research-agent/main/INDEX.md
Open the files the index lists (same base URL plus the path) and build on them instead of repeating
the work. Check the date of a report before relying on it. The library is read-only from here: new
research is requested in the Research Agent project.
