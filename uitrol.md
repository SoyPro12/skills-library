# Uitrol van de superprompt

Elk project van Jonas volgt [superprompt.md](superprompt.md). Komt er iets bij in de superprompt, dan gaat het naar elk project hieronder. Nieuwe projecten krijgen de volledige prompt en komen in de tabel.

| Project | Repo | Map in de vault | Laatst gelijkgezet |
|---|---|---|---|
| Skills | SoyPro12/skills-library | Skills | 2026-12-31 |
| KitchenAid | Wazig-be/kitchenaid | Kitchen App | 2026-12-31 |
| Research agent | SoyPro12/research-agent | Research Agent | 2026-12-31 |
| Werkplanning Sarah | SoyPro12/werkplanning-sarah | Werkplanning Sarah | 2026-12-31 |
| Voedselverspilling zorgcentrum | SoyPro12/voedselverspilling-zorgcentrum | Voedselverspilling Zorgcentrum | 2026-12-31 |
| Game (Robot Roguelite) | SoyPro12/curly-octo-sniffle | Game | 2026-12-28 |
| Wifi checker | SoyPro12/wifi-checker | Wifi checker | 2026-12-31 |
| PC Checker | SoyPro12/pc-checker (privé) | zie de CLAUDE.md van het project | 2026-12-31 |

Privéprojecten die nog niet openbaar genoemd zijn, staan niet in deze tabel maar in het projectgeheugen van Skills.

## Stappen

1. Zoek nieuwe projecten: vergelijk de repo's van Jonas met de tabel en het projectgeheugen. Een repo die er niet in staat en van een project van Jonas is, krijgt de volledige superprompt. Twijfel je of het een project is, vraag het Jonas.
2. Haal per project de hoofdbranch op en maak een branch `claude/superprompt-JJJJ-MM-DD`. Staat er nog een open PR van de vorige uitrol, werk dan die bij. Lees de CLAUDE.md van het project: strengere regels daar gaan voor.
3. Draai `python3 scripts/uitrol.py <pad>`. Een project zonder vault-sectie vraagt ook `--map "<map in de vault>"`. Het script leest alles uit superprompt.md en vult aan. Het verwijdert alleen Playwright MCP uit `.mcp.json`.
4. Doe met de hand wat het script meldt, en wat het niet kent: een nieuw deel in de superprompt, een gewijzigde tekst van een bestaande regel onder "Basis-skills", of een wijziging in de vault-skill. Pas de tekst aan het project aan.
5. Installeert het script een skill niet (archify, archify-pr, find-skills), gebruik dan het commando uit de superprompt. In een cloud-sessie is `archify.si` niet bereikbaar; installeer archify dan vanuit `tt-a1i/archify`. De skill `playwright-cli` installeer je met `npx -y @playwright/cli@latest install --skills=claude`.
6. Schrijf `vault-updates/JJJJ-MM-DD-superprompt.md`, draai de controles van het project en open een PR. Zet de datum in de tabel.

Koos Jonas in een project andere werkinstructies, zet dan `<!-- uitrol: eigen werkinstructies -->` in de `CLAUDE.md` van dat project. Het script laat ze dan staan en meldt het. Voedselverspilling heeft die markering: daar worden oude regels genegeerd en niet geschrapt.

De Game-repo is groot: haal hem op met `--filter=blob:none --no-checkout` en `git sparse-checkout`.

## Nog mee te nemen bij de volgende uitrol

- Game: de werkinstructies van 2026-12-31 (vier regels voor elk model, en de regels over planning, kleine wijzigingen, Humanizer, diagrammen en claude-code-setup). Jonas vroeg om de Game die dag over te slaan.

## Nog door Jonas zelf te doen, één keer per toestel

- Context7 aanmelden via `/mcp`.
- `npx claude-mem telemetry disable` draaien, en `"CLAUDE_MEM_AUTO_UPDATE": "false"` zetten in `~/.claude-mem/settings.json`.
- `npm install -g @playwright/cli@latest` draaien.
- `uv tool install --python 3.13 skillspector` draaien.
