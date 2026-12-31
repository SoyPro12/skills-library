# Setup-prompt voor nieuwe projecten

Plak de prompt hieronder in de eerste sessie van een nieuw project (Claude Code, in de map van het project). Hij installeert de basislijst uit [baseline.md](baseline.md) op projectniveau en schrijft in `CLAUDE.md` wanneer het project elke skill moet gebruiken.

Laatst bijgewerkt: 2026-12-31. Komt er een skill bij in baseline.md, voeg hem dan hier toe in stap 2 en 3 en pas deze datum aan. superpowers staat bewust niet in deze prompt.

Stap 1 tot 3 staan ook letterlijk in [superprompt.md](superprompt.md) (daar stap 3 tot 5). Pas je hier iets aan, doe dat daar ook en zet de datum "Gelijk met setup-prompt.md" in superprompt.md op vandaag.

```
Zet dit project op met mijn basis-skills (Jonas, antwoord in het Nederlands). Installeer ze op projectniveau, zodat ze in de repo vastliggen, en zorg dat het project ze ook echt gebruikt.

1. Controleer eerst wat er al is: `claude plugin list`, `claude mcp list`, `npx skills list` en een bestaande CLAUDE.md. Sla over wat al geïnstalleerd is. Bekijk bij twijfel de README van de repo voor het actuele installatiecommando; die gaat voor op wat hieronder staat.

2. Installeer (scope project, zodat het in .claude/settings.json en .mcp.json terechtkomt):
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

3. Voeg aan CLAUDE.md (maak het aan als het niet bestaat) een sectie "Basis-skills" toe met deze regels, aangepast aan wat dit project doet:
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

4. Draai nu de claude-code-setup automation-recommender op dit project en toon mij de aanbevelingen. Voer ze niet uit zonder mijn ja.

5. Sluit af met een kort overzicht: wat er geïnstalleerd is, wat al aanwezig was, wat mislukte, en de toegevoegde CLAUDE.md-sectie. Commit .claude/settings.json, .claude/skills/, skills-lock.json, .mcp.json en CLAUDE.md met de boodschap "Basis-skills opzetten".
```
