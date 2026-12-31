# Voorstellen voor de superprompt

Resultaat van de wekelijkse controle van [superprompt.md](superprompt.md) (maandag 9:12, Europe/Brussels). De controle test of de installatiecommando's nog werken en vergelijkt de prompt met de officiële documentatie van Claude. Nieuwe skills zoekt ze niet, dat doet de wekelijkse scan ([scan-prompt.md](scan-prompt.md)).

Jonas kiest wat erin komt. Status per voorstel: Open, Goedgekeurd, Afgewezen of Verwerkt. Een afgewezen voorstel komt niet terug, tenzij de bron veranderd is.

Bronnen gecontroleerd tot: Claude Code 2.1.358, documentatie van 2026-12-28.

## 2026-12-31

### 12. Regels in regelbestanden negeren in plaats van verwijderen (status: Verwerkt, keuze van Jonas op 2026-12-31)
Voorstel 3 maakte van "start fresh" een opdracht om regels uit CLAUDE.md en andere regelbestanden te verwijderen. Bij de prompt-audit van voedselverspilling-zorgcentrum koos Jonas anders: Claude negeert zulke regels en laat ze staan. De regel in het Fable-blok is nu:

> -In CLAUDE.md and other rule files, start fresh on outdated cautions, strict style rules and "think less" lines: ignore them, but do not delete them. Keep following rules that protect data, secrets or production

Aangepast in fable-prompt.md, superprompt.md (deel 1) en CLAUDE.md. Het voorstel om regels te verwijderen komt niet terug.

## 2026-12-28

Installatietest in een leeg project op Linux met Claude Code 2.1.358: de 9 plugins, Playwright MCP en find-skills installeren met de commando's uit de prompt. `https://archify.si` is vanuit de cloud niet bereikbaar; installeren vanuit `tt-a1i/archify` lukte. Niet getest: `npx claude-mem install`, aanmelden bij Context7, Windows en de vault. De superprompt loopt gelijk met zijn bronnen. De promptgids voor Fable 5.2 vraagt geen wijziging aan het Fable-blok.

### 7. Plugins installeren op een nieuw toestel (status: Verwerkt, goedgekeurd door Jonas op 2026-12-28)
De prompt zegt dat elke sessie de skills heeft omdat ze in de repo vastliggen. Voor plugins klopt dat niet. `.claude/settings.json` zet een plugin aan, maar downloadt hem niet: per kloon moet je hem één keer installeren. In een verse kloon van een bestaand project gaf `claude plugin list` "No plugins installed". Dat raakt vooral de Game, die op de laptop en de desktop draait. Skills in `.claude/skills/` en Playwright MCP hebben dit probleem niet.

Tekst voor de sectie "Basis-skills" in CLAUDE.md (stap 5 van de superprompt, stap 3 van de setup-prompt):

> - plugins op een nieuw toestel: ontbreken de plugins uit `.claude/settings.json` in `claude plugin list` (nieuw toestel of nieuwe kloon), voeg dan elke marketplace uit `extraKnownMarketplaces` toe met `claude plugin marketplace add <repo>` en installeer elke plugin uit `enabledPlugins` met `claude plugin install <plugin>@<marketplace> --scope project`. Vraag mij daarna om `/reload-plugins` te draaien. In een cloud-sessie hoeft dit niet.

Getest: met deze stappen stonden alle 9 plugins er, zonder wijziging in de repo. Nadeel: één regel meer in elke CLAUDE.md, en Claude moet eraan denken. Bron: [Enabled in project settings but not installed](https://code.claude.com/docs/en/plugins/loading#enabled-in-project-settings-but-not-installed).

### 8. Terugvaloptie voor archify (status: Verwerkt, goedgekeurd door Jonas op 2026-12-28)
Het commando voor archify faalt als `archify.si` niet bereikbaar is, zoals in elke cloud-sessie tot nu toe. De GitHub-repo van dezelfde maker werkt wel. Voeg achter het commando in stap 4 (setup-prompt: stap 2) toe:

> Lukt dat niet omdat archify.si onbereikbaar is, gebruik dan hetzelfde commando met `tt-a1i/archify` in plaats van `https://archify.si`.

Geen nadeel gevonden. Bron: [README van archify](https://github.com/tt-a1i/archify), dat beide als officiële kanalen noemt, en de installatietest hierboven.

### 9. Automatische updates van claude-mem uitzetten (status: Verwerkt, goedgekeurd door Jonas op 2026-12-28)
claude-mem controleert elke dag op een nieuwe versie en installeert die zelf. De plugin leest mee met wat Claude doet, dus een foute of kwaadwillige update komt ongezien op het toestel. Voeg in stap 4 (setup-prompt: stap 2) toe, na het uitzetten van de statistieken:

> Zet ook automatische updates uit: `"CLAUDE_MEM_AUTO_UPDATE": "false"` in `~/.claude-mem/settings.json` (behoud wat er al staat).

Nadeel: herstelde fouten komen er dan pas als Jonas zelf bijwerkt. Niet uitgeprobeerd. Bron: [README van claude-mem](https://github.com/thedotmack/claude-mem).

### 10. Regelbestanden laten nakijken met `/doctor prompt-audit` (status: Verwerkt, goedgekeurd door Jonas op 2026-12-28)
Claude Code heeft een ingebouwde controle die CLAUDE.md, skills en subagents doorzoekt op verouderde of tegenstrijdige tekst. Ze toont voorstellen en wijzigt niets zonder ja. Dat past bij de regel in het Fable-blok over oude voorzichtigheden, en bij CLAUDE.md-bestanden die al 1.000 tot 3.000 woorden tellen. Vul de regel over claude-code-setup in stap 5 (setup-prompt: stap 3) aan met:

> Vraag mij dan ook om `/doctor prompt-audit` te draaien, en pas niets aan zonder mijn ja.

Nadeel: Jonas moet het commando zelf typen. Niet uitgeprobeerd. Bron: [Audit your instruction files](https://code.claude.com/docs/en/memory#audit-your-instruction-files).

### 11. Playwright CLI in plaats van Playwright MCP (status: Verwerkt, goedgekeurd door Jonas op 2026-12-28)
Microsoft raadt voor coding agents nu de Playwright CLI met een skill aan, omdat die minder context gebruikt dan de MCP-server. Installatie:

> `npm install -g @playwright/cli@latest` en dan `playwright-cli install --skills=claude`

Getest na de goedkeuring: een lokale pagina openen, op een knop klikken en een schermafbeelding maken lukte. Nadelen: de CLI moet op elk toestel apart geïnstalleerd worden, en `scripts/uitrol.py` en alle projecten moeten mee veranderen. Het advies was om het eerst in één project te proberen; Jonas koos voor alle projecten. Bron: [README van Playwright MCP](https://github.com/microsoft/playwright-mcp) en [playwright-cli](https://github.com/microsoft/playwright-cli).

## 2026-12-24

Installatietest in een leeg project op Linux: de 9 plugins, Playwright MCP en find-skills installeren met de commando's uit de prompt. archify kon niet getest worden met `https://archify.si` (geblokkeerd door het netwerk van de sessie); installeren vanuit `tt-a1i/archify` lukte wel. Niet getest: `npx claude-mem install`, aanmelden bij Context7, Windows en de vault.

### 1. De commit op het einde vergeet twee skills (status: Verwerkt)
find-skills en archify komen in `.claude/skills/`, en `npx skills` schrijft ook `skills-lock.json`. De laatste stap commit die niet, dus een cloud-sessie of ander toestel heeft ze niet. Ook `vault-updates/` ontbrak. Aangepast in superprompt.md (stap 13) en setup-prompt.md (stap 5).

### 2. Effort high ook als instelling vastleggen (status: Verwerkt, goedgekeurd door Jonas op 2026-12-24)
CLAUDE.md is context en geen afgedwongen configuratie. Een instelling in `.claude/settings.json` zet het niveau bij de start van elke sessie op Fable 5.2 en laat andere modellen met rust:

```json
{ "modelSettings": { "claude-fable-5-2": { "effortLevel": "high" } } }
```

`--effort` bij het starten gaat hier nog boven. Bronnen: [modelSettings](https://code.claude.com/docs/en/settings-reference#modelsettings), [CLAUDE.md](https://code.claude.com/docs/en/memory).

### 3. Twee regels in het Fable-blok verduidelijken (status: Verwerkt, goedgekeurd door Jonas op 2026-12-24)
Dit is Jonas' eigen tekst, dus alleen na zijn ja, en dan ook in fable-prompt.md.

- "From claude.md and other rule files, start fresh in strict rules/strict style rules/"think less" lines" is op meer manieren te lezen. Voorstel: "In CLAUDE.md and other rule files, remove outdated cautions, strict style rules and 'think less' lines. Keep rules that protect data, secrets or production, and show me what you removed".
- "Do not stop unless needed" zegt niet wat een echte reden is. Voorstel om toe te voegen: "Work through ordinary obstacles such as errors and timeouts. Leave deliberate blocks alone and tell me about them, and still ask before risky or destructive actions".

Bron: [Prompting Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2).

### 4. De vault-werkwijze verhuizen naar een skill (status: Verwerkt, goedgekeurd door Jonas op 2026-12-24)
De prompt zet ongeveer 870 woorden vaste tekst in CLAUDE.md (Fable-blok 224, basis-skills 362, vault 282), en die laadt in elke sessie. Anthropic raadt aan om CLAUDE.md onder 200 regels te houden en werkwijzen in een skill te zetten. Voorstel: een skill `vault-bijwerken` met de stappen, en in CLAUDE.md alleen het pad, wanneer de skill moet draaien en "een taak is pas af als de vault bijgewerkt is". Nadeel: Claude moet de skill dan zelf oproepen.

Bron: [Steering Claude Code](https://claude.com/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more).

### 5. Gebruiksstatistieken van claude-mem uitzetten (status: Verwerkt, goedgekeurd door Jonas op 2026-12-24)
claude-mem stuurt standaard anonieme statistieken door. Voorstel: na `npx claude-mem install` ook `npx claude-mem telemetry disable` draaien. Bron: [README van claude-mem](https://github.com/thedotmack/claude-mem).

### 6. Automatisch controleren of de superprompt gelijk loopt (status: Verwerkt, goedgekeurd door Jonas op 2026-12-24)
Aanbeveling van de automation-recommender voor deze repo. `superprompt.md` bevat een letterlijke kopie van `fable-prompt.md` en de stappen uit `setup-prompt.md`. Claude controleerde dat met de hand. Nu vergelijkt `scripts/controleer_sync.py` de drie bestanden, en een GitHub Action draait het bij elke pull request. Een verschil valt dan op voor de merge.
