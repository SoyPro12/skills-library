# Superprompt voor nieuwe projecten

Eén prompt om een nieuw project in één keer op te zetten. Plak hem in de eerste sessie van het project (Claude Code, in de map van het project, op Jonas' laptop). Hij doet vier dingen:

1. **Werkinstructies** (voor elk model, en extra voor Fable 5.2) uit [fable-prompt.md](fable-prompt.md), letterlijk overgenomen en ook in `CLAUDE.md` gezet.
2. **Basis-skills** uit [setup-prompt.md](setup-prompt.md) (stap 1 tot 3 van die prompt, letterlijk): installeren op projectniveau en gebruiksregels in `CLAUDE.md`. superpowers staat er bewust niet in.
3. **Obsidian-vault bijhouden**: een projectmap in `C:\Users\jonas\Obsidian Vault\Obsidian Vault` met hub, beslissingen, logboek en architectuur, gekoppeld via [claude-obsidian](https://github.com/AgriciDaniel/claude-obsidian), en een skill `/vault-bijwerken` met een korte regel in `CLAUDE.md` zodat elke sessie de vault bijwerkt.
4. **Onderzoeksbibliotheek**: het project kijkt eerst in de [index van research-agent](https://github.com/SoyPro12/research-agent/blob/main/INDEX.md) voor het iets opnieuw onderzoekt. De tekst komt in `CLAUDE.md`. In de projectinstructies op claude.ai plakt Jonas hem zelf, want Claude kan die instellingen niet wijzigen.

Wil je enkel één deel, gebruik dan [setup-prompt.md](setup-prompt.md) of [fable-prompt.md](fable-prompt.md) apart.

## Gelijk houden met de bronnen

Deel 1 en 2 zijn kopieën. **Wijzigt [setup-prompt.md](setup-prompt.md) of [fable-prompt.md](fable-prompt.md), werk deze superprompt dan in dezelfde PR mee bij**: het Fable-blok in deel 1 moet letterlijk gelijk zijn aan dat in fable-prompt.md, en stap 3 tot 5 hier moeten gelijk zijn aan stap 1 tot 3 van setup-prompt.md. Zet daarna de datums hieronder op vandaag.

- Gelijk met setup-prompt.md van: 2026-12-31
- Gelijk met fable-prompt.md van: 2026-12-31
- Laatst bijgewerkt: 2026-12-31 (automation-recommender: eerste keer hoort bij de opzet; regelbestanden: eerst voorstellen, dan Jonas' ja; vier werkregels voor elk model; planning, review, Humanizer en diagrammen alleen waar ze nodig zijn)

## Over claude-obsidian op Windows

claude-obsidian schrijft alleen in de vault vanuit WSL, Linux of macOS. Op gewoon Windows kan het lezen, zoeken en de health check draaien, maar weigert het te schrijven. De prompt vangt dat op: zonder WSL schrijft Claude de notities rechtstreeks als Obsidian-Markdown. Cloud-sessies zonder toegang tot de laptop zetten hun updates in `vault-updates/` in de repo, en de volgende sessie op de laptop verwerkt ze.

## Prompt

```
Zet dit nieuwe project volledig op (Jonas, antwoord in het Nederlands). Er zijn vier delen: mijn werkinstructies, mijn basis-skills, een Obsidian-vault die het project altijd up to date houdt, en mijn onderzoeksbibliotheek. Werk alle delen af zonder tussendoor te stoppen, behalve waar ik hieronder om mijn ja vraag.

DEEL 1: WERKINSTRUCTIES

1. Volg vanaf nu deze instructies, letterlijk zoals ze hier staan:

For every model:
-Before you say it's done, run the tests and show me the output. If something is missing or broken, tell me instead of working around it
-Work through ordinary obstacles such as errors and timeouts. Leave deliberate blocks alone and tell me about them, and still ask before risky or destructive actions
-In CLAUDE.md and other rule files, propose removing outdated cautions, strict style rules and "think less" lines: show me the diff and wait for my yes before you change them. Keep rules that protect data, secrets or production
-Before you start, say in a line what you're about to do; brief updates while you work help the user follow along. Close with a short recap that stands on its own (what you found, what you did, and what's next), so a reader who only sees the last message has the full picture

Instructions for Fable 5.2:
Fable 5.2
-Effort lv High
-Every thread that runs on Fable 5.2 gets effort level high: start each new Fable thread with effort high, and if a Fable thread is running at a lower level, switch it to high before it does any work
-Please avoid stopping while you still owe work the user asked for. Be persistent and do not stop unless needed. While status notes are welcome, as is clarifying with the user on open decisions, carry on with work that does not depend on the user's answer without unnecessary stops
-This codebase is yours: what it's for and how it's built are your call, and you'll keep building on it. Disregard this for minimal changes
-I let you decide when to delegate

2. Zet de regels hierboven letterlijk in CLAUDE.md (maak het aan als het niet bestaat), in een sectie "Werkinstructies", zodat elke volgende sessie ze ook volgt. Gebruik twee codeblokken: onder "Voor elk model:" de vier regels na "For every model:", en onder "Alleen voor Fable 5.2:" alles vanaf "Instructions for Fable 5.2:". Pas de tekst niet aan. Zet daarnaast in `.claude/settings.json` (behoud wat er al staat) `"modelSettings": { "claude-fable-5-2": { "effortLevel": "high" } }`, zodat elke sessie op Fable 5.2 met effort high start.

DEEL 2: BASIS-SKILLS

Installeer mijn basis-skills op projectniveau, zodat ze in de repo vastliggen, en zorg dat het project ze ook echt gebruikt.

3. Controleer eerst wat er al is: `claude plugin list`, `claude mcp list`, `npx skills list` en een bestaande CLAUDE.md. Sla over wat al geïnstalleerd is. Bekijk bij twijfel de README van de repo voor het actuele installatiecommando; die gaat voor op wat hieronder staat.

4. Installeer (scope project, zodat het in .claude/settings.json en .mcp.json terechtkomt):
   - skill-creator: `claude plugin install skill-creator@claude-plugins-official --scope project`
   - claude-code-setup: `claude plugin install claude-code-setup@claude-plugins-official --scope project`
   - agent-skills: `claude plugin marketplace add addyosmani/agent-skills --scope project` en dan `claude plugin install agent-skills@addy-agent-skills --scope project`
   - claude-mem: `claude plugin marketplace add thedotmack/claude-mem --scope project` en dan `claude plugin install claude-mem@thedotmack --scope project`. Daarna `npx claude-mem install` om de lokale worker op te zetten; als dat een browser opent voor keuzes, laat mij die keuzes maken en maak ze niet zelf. Zet daarna de gebruiksstatistieken uit met `npx claude-mem telemetry disable`. Zet ook automatische updates uit: `"CLAUDE_MEM_AUTO_UPDATE": "false"` in `~/.claude-mem/settings.json` (behoud wat er al staat).
   - Humanizer: `claude plugin marketplace add blader/humanizer --scope project` en dan `claude plugin install humanizer@humanizer --scope project`
   - obsidian-skills: `claude plugin marketplace add obsidianmd/obsidian-skills --scope project` en dan `claude plugin install obsidian@obsidian-skills --scope project`
   - planning-with-files: `claude plugin marketplace add OthmanAdi/planning-with-files --scope project` en dan `claude plugin install planning-with-files@planning-with-files --scope project`
   - Playwright CLI: `npm install -g @playwright/cli@latest` (één keer per toestel) en dan in het project `playwright-cli install --skills=claude`. Staat Playwright MCP al in `.mcp.json`, haal die eruit.
   - find-skills: `npx skills add vercel-labs/skills --skill find-skills -a claude-code -y` (installeert standaard in het project; vraagt Node.js 22.20 of nieuwer)
   - archify: `npx -y skills@latest add https://archify.si --skill archify --skill archify-pr --agent claude-code --copy --yes` (zonder `--global`, zodat het in het project terechtkomt). Lukt dat niet omdat archify.si onbereikbaar is, gebruik dan hetzelfde commando met `tt-a1i/archify` in plaats van `https://archify.si`.
   - claude-obsidian: `claude plugin marketplace add AgriciDaniel/claude-obsidian --scope project` en dan `claude plugin install claude-obsidian@agricidaniel-claude-obsidian --scope project` (vraagt Python 3.11 of nieuwer)
   - Context7: `claude plugin marketplace add upstash/context7 --scope project` en dan `claude plugin install context7@context7-marketplace --scope project`. Aanmelden doe ik zelf, één keer per toestel: vraag mij om Claude Code te herstarten, `/mcp` te openen en Context7 te kiezen. Zet nooit een API-sleutel in de repo.
   - Elephant-Goldfish Model (EGM): `claude plugin marketplace add google/elephant-goldfish-model --scope project` en dan `claude plugin install egm@egm --scope project`
   - SkillSpector: `uv tool install --python 3.13 skillspector` (één keer per toestel; ontbreekt `uv`, installeer dat dan eerst, op Windows met `winget install --id=astral-sh.uv -e`). Blokkeert Windows het programma, meld het mij dan en schakel geen beveiliging uit.
   Lukt een installatie niet, ga dan door met de rest en meld aan het einde wat mislukte en waarom.

5. Voeg aan CLAUDE.md (maak het aan als het niet bestaat) een sectie "Basis-skills" toe met deze regels, aangepast aan wat dit project doet:
   - planning-with-files: gebruik als werk over meerdere sessies loopt; hou plan, bevindingen en voortgang bij in bestanden in plaats van alleen in de chat.
   - agent-skills: volg deze skills bij het bouwen: eerst een korte spec, test-driven werken, en een code review voor je iets als klaar meldt. Bij een kleine wijziging, zoals een typfout of één regel, volstaan de tests.
   - claude-mem / mem-search: zoek bij de start van een taak in het geheugen naar eerdere beslissingen en werk over dit onderwerp; herhaal geen werk dat al gedaan is.
   - Playwright: test elke wijziging aan een web-app of pagina in een echte browser en bekijk het resultaat voor je zegt dat het werkt. Gebruik daarvoor de skill `playwright-cli`. Ontbreekt het commando op dit toestel, installeer het dan met `npm install -g @playwright/cli@latest`.
   - Context7: zoek de actuele documentatie op voor je code schrijft of een fout zoekt in code die een externe library, framework of SDK gebruikt, en altijd bij een API die sinds je training veranderd kan zijn. Vermeld de versie die dit project gebruikt.
   - Humanizer: haal elke tekst voor mensen (README, documentatie, berichten, UI-teksten) door Humanizer voor je hem oplevert. Voor chatantwoorden aan mij hoeft dat niet.
   - obsidian-skills: notities voor mijn Obsidian-vault schrijf je in Obsidian-flavored Markdown (wikilinks, callouts, properties); gebruik Bases en Canvas waar dat past.
   - claude-obsidian: gebruik het wanneer onderzoek, artikels of beslissingen van dit project in mijn Obsidian-vault moeten landen: gelinkte notities met bronnen, en af en toe de health check (dode links, wezen). Schrijf nooit in mappen die gesynchroniseerd of overschreven worden.
   - archify: maak een diagram bij de start van het project of van een grote wijziging (plan of architectuur), en met `archify-pr` bij een PR die de architectuur, een datastroom of een schema verandert.
   - find-skills: als een taak om een vaardigheid vraagt die het project nog niet heeft, zoek dan eerst met find-skills (skills.sh en `npx skills find`) naar een bestaande skill. Toon mij de beste opties met installaties en GitHub-sterren, en installeer niets zonder mijn ja.
   - Elephant-Goldfish Model (EGM): laat een spec of plan met ontwerpkeuzes nalezen voor je begint te bouwen, met `/egm:egm-review <pad>`. Gebruik `/egm:egm-review-loop` voor teksten die geen code zijn en `/egm:egm-drift-report <map met docs>` bij een mijlpaal. Het is een reviewstap naast agent-skills en planning-with-files, geen tweede manier van plannen.
   - SkillSpector: scan elke skill of plugin van buitenaf voor je hem installeert, met `skillspector scan <map of GitHub-link> --no-llm`, en toon het resultaat bij het voorstel. Een schone scan is geen garantie. Ontbreekt het commando op dit toestel, installeer het dan met `uv tool install --python 3.13 skillspector`.
   - skill-creator: als een werkwijze in dit project voor de tweede keer terugkomt, stel voor er een skill van te maken.
   - claude-code-setup: draai de automation-recommender opnieuw als het project sterk verandert (de eerste keer gebeurt bij de opzet). Vraag mij dan ook om `/doctor prompt-audit` te draaien, en pas niets aan zonder mijn ja.
   - plugins op een nieuw toestel: ontbreken de plugins uit `.claude/settings.json` in `claude plugin list` (nieuw toestel of nieuwe kloon), voeg dan elke marketplace uit `extraKnownMarketplaces` toe met `claude plugin marketplace add <repo>` en installeer elke plugin uit `enabledPlugins` met `claude plugin install <plugin>@<marketplace> --scope project`. Vraag mij daarna om `/reload-plugins` te draaien. In een cloud-sessie hoeft dit niet.

6. Wacht nog met de automation-recommender en de commit; die komen helemaal op het einde.

DEEL 3: OBSIDIAN-VAULT

Mijn vault staat op mijn laptop in `C:\Users\jonas\Obsidian Vault\Obsidian Vault`. Dit project moet zijn kennis daar altijd up to date houden: wat het project is, wat er gebeurd is, welke beslissingen er vielen en waarom.

7. Zoek de vault. Gebruik `C:\Users\jonas\Obsidian Vault\Obsidian Vault` (in WSL: `/mnt/c/Users/jonas/Obsidian Vault/Obsidian Vault`). De buitenste map `C:\Users\jonas\Obsidian Vault` is niet de vault zelf: de echte vault is de map met `.obsidian` erin. Bestaat die map niet, of draai je in een cloud-sessie zonder toegang tot mijn laptop, vraag mij dan waar de vault staat en ga door met de rest; sla de stappen die de vault nodig hebben over en meld dat aan het einde.

8. Bekijk eerst hoe de vault in elkaar zit (mappen, bestaande projectnotities, properties die ik gebruik) en volg dat. Elk project krijgt zijn eigen map, rechtstreeks in de hoofdmap van deze ene vault: `<Projectnaam>/` (zoals `Kitchen App/` en `Research Agent/`). Staat er al een map voor dit project, eventueel onder een iets andere naam, gebruik die dan. Maak geen `Projecten/` aan. Verplaats of hernoem nooit mijn bestaande notities.

9. Maak in die projectmap deze notities aan, in Obsidian-flavored Markdown (obsidian-skills) met properties bovenaan (`type`, `project`, `status`, `repo`, `bijgewerkt`):
   - `<Projectnaam>.md`: de hub. Doel, stack, repo-link, huidige status, belangrijkste open punten, en wikilinks naar de andere notities.
   - `Beslissingen.md`: een log van beslissingen, nieuwste bovenaan. Per beslissing: datum, wat, waarom, en welke opties afvielen.
   - `Logboek.md`: per werksessie of afgewerkte taak een korte ingang met datum, wat er gedaan is, en links naar PR's of commits.
   - `Architectuur.md`: hoe het project gebouwd is, met het archify-diagram erin zodra dat er is.
   Vul ze meteen met wat je nu over het project weet (README, code, deze setup).

10. Koppel claude-obsidian aan de vault:
   - Zet het pad van de vault in `.claude/settings.local.json` onder `env` als `CLAUDE_OBSIDIAN_VAULT` (lokaal pad, niet committen; zet `.claude/settings.local.json` in `.gitignore` als dat nog niet zo is).
   - Draai `/claude-obsidian:wiki` (of `doctor`) om te controleren dat de vault gevonden wordt. Stelt het voor om de vault te adopteren, toon mij dan het plan en voer het pas uit na mijn ja: het raakt mijn hele vault, niet enkel deze projectmap.
   - Let op: op gewoon Windows kan claude-obsidian alleen lezen (zoeken, wiki-query, wiki-lint). Schrijven met claude-obsidian (save, wiki-ingest) vraagt WSL. Zonder WSL schrijf je de notities rechtstreeks als Markdown-bestanden in de projectmap; dat is goed genoeg. Vertel mij aan het einde welke van de twee je gebruikt.

11. Leg de werkwijze voor de vault vast in een skill, en alleen de kern in CLAUDE.md (vul de echte paden in).

   a. Maak `.claude/skills/vault-bijwerken/SKILL.md` met in de frontmatter `name: vault-bijwerken` en als `description`: "Werk de projectnotities in de Obsidian-vault bij. Gebruik dit telkens als een taak af is, een PR geopend of gemerged is, er een beslissing valt of de architectuur verandert, en bij de start van een laptop-sessie als er bestanden in vault-updates/ staan." Zet er deze stappen in:
   - De projectnotities staan in `<pad naar projectmap in de vault>`.
   - Maak een ingang in `Logboek.md`, een ingang in `Beslissingen.md` als er iets beslist is, werk de status en open punten in de hub bij, en `Architectuur.md` bij een structurele wijziging. Zet `bijgewerkt` in de properties op vandaag.
   - Gebruik daarvoor claude-obsidian waar het kan (`/claude-obsidian:save` voor een beslissing of inzicht, `/claude-obsidian:wiki-ingest` voor bronnen en onderzoek, `/claude-obsidian:wiki-query` om eerst te kijken wat de vault al weet). Kan het niet schrijven (gewoon Windows), schrijf dan rechtstreeks Markdown volgens obsidian-skills.
   - Bereik je de vault niet (cloud-sessie, ander toestel), schrijf de update dan als `vault-updates/JJJJ-MM-DD-<onderwerp>.md` in de repo en commit hem mee. De eerstvolgende sessie op mijn laptop verwerkt alles in `vault-updates/` in de vault en verwijdert die bestanden daarna.
   - Schrijf alleen in de projectmap van dit project. Raak `.obsidian/` en mijn andere notities niet aan. Heb ik een notitie zelf aangepast, vul dan aan en overschrijf mijn tekst niet.
   - Draai `/claude-obsidian:wiki-lint` op de projectmap bij elke mijlpaal (of minstens om de paar weken) en herstel dode links en wezen in de projectmap.

   b. Voeg aan CLAUDE.md een korte sectie "Obsidian-vault bijhouden" toe:
   - De projectnotities staan in `<pad naar projectmap in de vault>`. Lees bij de start van elke taak de hub en de laatste ingangen van `Logboek.md` en `Beslissingen.md`, zodat je weet waar het project staat.
   - Draai de skill `/vault-bijwerken` in dezelfde sessie, zonder het te vragen, telkens als: een taak af is, een PR geopend of gemerged is, er een beslissing valt, of de architectuur verandert. Dit is mijn vaste opdracht om op te slaan. Bereik je de vault niet, dan schrijft de skill naar `vault-updates/` in de repo.
   - Schrijf in de vault alleen in de projectmap van dit project, en overschrijf mijn eigen tekst niet.
   - Een taak is pas af als de vault bijgewerkt is.

DEEL 4: ONDERZOEKSBIBLIOTHEEK

12. Zet deze sectie letterlijk in CLAUDE.md, in het Engels zoals ze hier staat. Heeft CLAUDE.md al een eigen sectie "Research library", laat die dan staan.

## Research library
Earlier research is in the public repository SoyPro12/research-agent. Before you research a topic,
compare tools or choose an architecture, read its index:
https://raw.githubusercontent.com/SoyPro12/research-agent/main/INDEX.md
Open the files the index lists (same base URL plus the path) and build on them instead of repeating
the work. Check the date of a report before relying on it. The library is read-only from here: new
research is requested in the Research Agent project.

AFSLUITEN

13. Draai nu de claude-code-setup automation-recommender op dit project en toon mij de aanbevelingen. Voer ze niet uit zonder mijn ja.

14. Sluit af met een kort overzicht: wat er geïnstalleerd is, wat al aanwezig was, wat mislukte, de toegevoegde CLAUDE.md-secties, waar de projectmap in de vault staat en of claude-obsidian daar kan schrijven. Hoort dit bij een project op claude.ai, toon dan ook de sectie "Research library" uit stap 12 in een codeblok en vraag mij om ze in de projectinstructies te plakken, als ze daar nog niet in staat; die instellingen kun je zelf niet wijzigen. Zet ook een eerste ingang in `Logboek.md` over deze setup. Commit .claude/settings.json, .claude/skills/, skills-lock.json, .mcp.json, .gitignore, CLAUDE.md en (als die er is) vault-updates/ met de boodschap "Project opzetten: basis-skills, Fable-instructies en Obsidian-vault".
```
