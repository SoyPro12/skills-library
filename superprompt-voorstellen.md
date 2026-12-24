# Voorstellen voor de superprompt

Resultaat van de wekelijkse controle van [superprompt.md](superprompt.md) (maandag 9:12, Europe/Brussels). De controle test of de installatiecommando's nog werken en vergelijkt de prompt met de officiële documentatie van Claude. Nieuwe skills zoekt ze niet, dat doet de wekelijkse scan ([scan-prompt.md](scan-prompt.md)).

Jonas kiest wat erin komt. Status per voorstel: Open, Goedgekeurd, Afgewezen of Verwerkt. Een afgewezen voorstel komt niet terug, tenzij de bron veranderd is.

Bronnen gecontroleerd tot: Claude Code 2.1.357, documentatie van 2026-12-24.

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
