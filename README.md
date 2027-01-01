# skills-library

Jonas' catalogus van interessante Claude/agent skills en repo's.

- [baseline.md](baseline.md): de basislijst, skills/repo's die in elk project thuishoren
- [setup-prompt.md](setup-prompt.md): prompt om een nieuw project op te zetten met de basislijst
- [fable-prompt.md](fable-prompt.md): werkinstructies voor threads die op Fable 5.2 draaien (effort high)
- [superprompt.md](superprompt.md): één prompt voor een nieuw project: Fable-instructies, basis-skills, een Obsidian-vault die up to date blijft en de onderzoeksbibliotheek
- [superprompt-voorstellen.md](superprompt-voorstellen.md): voorstellen uit de wekelijkse controle van de superprompt, met status
- [uitrol.md](uitrol.md): welke projecten de superprompt volgen en hoe een wijziging naar elk project gaat
- [scripts/uitrol.py](scripts/uitrol.py): zet een project-repo gelijk met de superprompt
- [scripts/controleer_sync.py](scripts/controleer_sync.py): controleert of `superprompt.md` gelijk loopt met zijn bronnen; draait op GitHub bij elke pull request
- [kern.md](kern.md): de regels die in elk project gelden, om één keer per toestel te laden
- [thuisbasis.md](thuisbasis.md): plan en proef om kopieën per project te vervangen door deze ene repo
- [catalog.md](catalog.md): alles wat bewaard is, per categorie, gesorteerd op GitHub-sterren
- [inbox.md](inbox.md): kandidaten uit de wekelijkse trending-scan, nog niet beoordeeld
- [mods/prompt-master](mods/prompt-master/README.md): mod voor Claude Code met een knop die je ruwe prompt herschrijft voor je hem verstuurt; te installeren via de marketplace `SoyPro12/skills-library`
- [projects.md](projects.md): korte profielen van Jonas' projecten, om voorstellen te matchen

## Werkwijze
1. Elke week scant Claude breed naar trending skills/repo's (GitHub, skills.sh, awesome-lijsten, skill-directories, Hacker News).
2. Nieuwe kandidaten komen in `inbox.md`.
3. Per project worden de beste matches voorgesteld. De scan stelt alleen voor en verandert niets in andere projecten.
4. Wat Jonas goedkeurt, verhuist naar `catalog.md`.
5. De scan stelt ook nieuwe items voor de basislijst voor; na goedkeuring komen ze in `baseline.md` en in `setup-prompt.md`.
6. `superprompt.md` bevat een letterlijke kopie van `setup-prompt.md` (stap 1 tot 3) en van `fable-prompt.md`. Wijzigt een van die twee, werk `superprompt.md` dan in dezelfde PR mee bij.
7. Wat er in `superprompt.md` bijkomt, gaat daarna met een pull request naar elk project ([uitrol.md](uitrol.md)).

Items met *(te bevestigen)* zijn gegokt op basis van de naam; corrigeer gerust.
