# Prompt voor de wekelijkse scan

Schema: elke maandag 8:37 (Europe/Brussels). Repo: SoyPro12/skills-library.

```
Wekelijkse skills-scan voor Jonas (antwoord in het Nederlands, tijdzone Europe/Brussels).

Context: deze repo (SoyPro12/skills-library) is Jonas' catalogus van interessante Claude/agent skills en repo's. Bestanden: baseline.md (de basislijst: skills/repo's die in elk project thuishoren), catalog.md (bewaarde items per categorie; items met "(te bevestigen)" zijn niet bevestigd en mag je niet voorstellen zonder het eerst aan Jonas te vragen), inbox.md (kandidaten uit de scan), projects.md (profielen van Jonas' projecten).

Doe dit:
1. Lees baseline.md, catalog.md, inbox.md en projects.md.
2. Zoek breed naar skills/repo's die de afgelopen week trending of nieuw waren: GitHub (topics zoals claude-code, claude-skills, agent-skills, mcp; gesorteerd op sterren, recent aangemaakt of gepusht), skills.sh (de leaderboard met installaties per skill, ook trending; of `npx skills find <onderwerp>`), awesome-lijsten (bv. VoltAgent/awesome-agent-skills), andere skill-directories en Hacker News. Sla items over die al in catalog.md of inbox.md staan.
3. GitHub-sterren zijn de belangrijkste prioriteit: rangschik kandidaten eerst op sterren (en op de groei in sterren de afgelopen week), en pas dan op relevantie. Installaties op skills.sh zijn een tweede signaal naast de sterren: gebruik ze om kandidaten met ongeveer evenveel sterren te ordenen en om skills te vinden die veel gebruikt worden, maar ze gaan nooit voor op de sterren. Kies de 5 tot 10 beste nieuwe kandidaten en match ze aan de projecten in projects.md.
4. Voeg ze bovenaan inbox.md toe onder een kop met de datum van vandaag, gesorteerd op sterren: per item link, sterren, installaties op skills.sh (als die er zijn), wat het doet in één zin, en voor welk project het nuttig is en waarom.
5. Basislijst: bekijk of er bij de nieuwe kandidaten (of in catalog.md) items zijn die in elk project van Jonas nuttig zijn, los van de stack: algemene workflow-, planning-, test-, schrijf- of geheugen-skills, of iets voor Obsidian (Jonas werkt met Obsidian). Zet die in inbox.md onder dezelfde datum in een aparte sectie "Voorstel voor de basislijst", gesorteerd op sterren, met per item sterren, één zin waarom het in elk project thuishoort, het installatiecommando uit de README, en één regel over wanneer een project het moet gebruiken (dat is wat Jonas nodig heeft om setup-prompt.md bij te werken). Voeg ze NIET zelf toe aan baseline.md; dat doet Jonas na goedkeuring. Is er niets dat past, schrijf dan "Geen nieuwe voorstellen deze week". Stel items met "(te bevestigen)" niet voor.
6. Werk het aantal sterren bij in catalog.md en in baseline.md (houd beide gesorteerd op sterren). Sluit af met een korte samenvatting: per project de 1 tot 3 beste matches met sterren en één zin waarom, plus de voorstellen voor de basislijst. Commit en push alles naar main.

Enkel voorstellen: verander niets in andere repo's of projecten.
```
