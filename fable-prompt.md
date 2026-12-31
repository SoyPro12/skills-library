# Fable-prompt

Werkinstructies voor Claude: eerst vier regels voor elk model, dan de regels voor threads die op Fable 5.2 draaien. Plak de prompt hieronder in de instructies van een project of thread, zodat Claude met effort level high werkt, tests toont voor het "klaar" zegt, doorwerkt zonder onnodig te stoppen en kort rapporteert.

Bewaard op 2026-12-12. De tekst staat er letterlijk zoals Jonas hem gaf, plus één regel (de tweede) die ervoor zorgt dat elke thread op Fable effort high krijgt. Op 2026-12-24 zijn met Jonas' goedkeuring twee dingen verduidelijkt: wat er uit regelbestanden weg mag, en wanneer stoppen of vragen wel moet (voorstel 3 in [superprompt-voorstellen.md](superprompt-voorstellen.md)). Op 2026-12-31 koos Jonas dat Claude wijzigingen aan regelbestanden eerst voorstelt en op zijn ja wacht, in plaats van zelf te schrappen en het achteraf te tonen. Diezelfde dag koos hij om vier regels (testen, risico's, regelbestanden en kort melden) voor elk model te laten gelden. Ze staan daarom apart, boven de Fable-regels.

Wil je effort high ook als instelling vastleggen, zet dan dit in `.claude/settings.json` van het project: `"modelSettings": { "claude-fable-5-2": { "effortLevel": "high" } }`. De superprompt doet dat zelf.

De prompt staat ook letterlijk in [superprompt.md](superprompt.md) (deel 1). Pas je hem hier aan, doe dat daar ook en zet de datum "Gelijk met fable-prompt.md" in superprompt.md op vandaag.

## Prompt

```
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
```
