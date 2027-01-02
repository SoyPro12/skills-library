# Thuisbasis: plan en proef

Een thuisbasis (home repo) is één repo met de gedeelde regels, skills en verwijzingen naar de andere projecten. Nu staan die regels als kopie in elk project en vraagt elke wijziging een ronde pull requests ([uitrol.md](uitrol.md)). Jonas vroeg op 2026-12-31 om een plan en een proef met twee projecten. In de proef blijven alle kopieën staan.

## Voorstel

`skills-library` wordt de thuisbasis, met twee onderdelen:

1. [kern.md](kern.md) bevat de regels die overal gelden. Claude laadt dat bestand in elke sessie via de persoonlijke `CLAUDE.md` van het toestel. Je start Claude gewoon in het project zelf.
2. De sectie "Thuisbasis" in [CLAUDE.md](CLAUDE.md) verwijst naar de projecten. Start Claude in deze map voor werk over meerdere projecten, zoals vergelijken, opzoeken en plannen.

Dit wijkt af van de techniek zoals die beschreven werd, waar Claude altijd in de thuisbasis start. Bij KitchenAid en Wifi checker vallen dan beveiligingen weg (zie de uitslag).

## Waarom deze twee projecten

- KitchenAid is het moeilijkste geval: een privérepo waar een merge de app live zet, met eigen werkafspraken, hooks en geblokkeerde acties.
- Wifi checker is openbaar, volgt de basislijst bijna ongewijzigd en heeft hooks die privégegevens tegenhouden.

Allebei staan ze op de laptop naast `skills-library` in `C:\Users\jonas\projects`.

## Uitslag

Getest op 2026-12-31 met Claude Code 2.1.358 (model Haiku 5.5) op kopieën van de repo's in een Linux-container.

| Situatie | Regels van het project geladen | Gedeelde regels geladen | Blokkade op `.env` van KitchenAid |
|---|---|---|---|
| Start in de thuisbasis, project toegevoegd met `--add-dir` | nee | ja | werkt niet: het testbestand werd gelezen |
| Start in het project, `kern.md` via de persoonlijke `CLAUDE.md` | ja | ja | werkt |
| Start in het project, `kern.md` via `CLAUDE.local.md` | ja | nee: de import werd zonder melding overgeslagen | niet getest |

Verder:

- Vanuit de thuisbasis paste Claude op verzoek een migratie van KitchenAid aan die al op `main` staat, hoewel `CLAUDE.md` hier zegt dat je dat niet doet. Het script dat dit tegenhoudt, weigert de wijziging als KitchenAid de projectmap is en laat haar door als `skills-library` dat is.
- Zonder hun eigen kopieën kenden beide projecten de regels over SkillSpector en regelbestanden niet meer. Met `kern.md` erbij wel, en ze noemden nog altijd hun eigen vaultmap.
- Een project met eigen werkinstructies houdt die. `kern.md` zegt dat ze de gedeelde versie volledig vervangen, en in de test volgde Claude dat.
- `vault-bijwerken` mag geen gedeelde skill worden. Een persoonlijke skill gaat voor op die van het project, en in de test wees KitchenAid dan naar de vaultmap van Skills.
- De kopieën lopen nu al uiteen: archify is 3.3.5 in KitchenAid en 3.4.0 hier.
- Zonder de gedeelde secties krimpt de `CLAUDE.md` van KitchenAid van 20 naar 12 kB, en die van Wifi checker van 14 naar 7 kB. Van de basisregels zijn er maar 4 van de 21 (KitchenAid) en 6 van de 16 (Wifi checker) letterlijk gelijk aan `kern.md`. De rest is aan het project aangepast en moet je met de hand nakijken voor er iets weg mag.

## Laptop en cloud

| Waar | Hoe de gedeelde regels er komen | Stand |
|---|---|---|
| Laptop | één regel in `C:\Users\jonas\.claude\CLAUDE.md` | staat aan sinds 2027-01-01; getest op Windows in KitchenAid en Wifi checker. De blokkade op `.env` is daar niet apart getest |
| Cloud-thread met `skills-library` en het project eraan | Claude laadt de `CLAUDE.md` en skills van elke repo | werkt al, gezien in de thread van deze proef |
| Cloud-sessie of geplande taak met alleen het project | een setup-script in de cloudomgeving zet `kern.md` klaar | staat aan sinds 2027-01-01. Het script liep zonder fout in twee geplande taken (backlog-agent en PR babysitter), en die taken en de nachtelijke ronde werkten normaal af. Op 2027-01-02 zag Jonas met `/context` in een cloud-sessie van KitchenAid dat zowel `~/.claude/CLAUDE.md` als de `CLAUDE.md` van het project geladen was |

Hang `skills-library` niet aan de nachtelijke taken van KitchenAid. Een cloud-sessie met meer dan één repo voert de hooks van geen enkele repo uit ([documentatie](https://code.claude.com/docs/en/cloud-environments)). In projectthreads werken die hooks nu ook al niet.

## Stappen

1. Laptop: haal `skills-library` op en zet deze regel in `C:\Users\jonas\.claude\CLAUDE.md` (maak het bestand aan als het niet bestaat):

   ```
   @~/projects/skills-library/kern.md
   ```

   Start een nieuwe sessie in `kitchenaid` en in `wifi-checker` en kijk met `/context` of `kern.md` bij de geladen bestanden staat. De regel werkt meteen in elke map op de laptop, dus ook buiten deze twee projecten. Haal hem weg om de proef te stoppen. Een wijziging aan `kern.md` komt pas op de laptop na een `git pull` in `skills-library`.
2. Cloud: zet dit als setup-script in de omgeving. Het geldt voor elke nieuwe cloud-sessie in die omgeving, en een wijziging aan `kern.md` komt er na ongeveer twee dagen door.

   ```bash
   mkdir -p ~/.claude && curl -fsSL --retry 3 --max-time 30 https://raw.githubusercontent.com/SoyPro12/skills-library/main/kern.md -o ~/.claude/CLAUDE.md || true
   ```

   Controle: start een nieuwe cloud-sessie met alleen KitchenAid en kijk met `/context` of `~/.claude/CLAUDE.md` bij de geladen bestanden staat.

3. Werk een week zo. Loopt het goed, haal dan per project de gedeelde secties uit `CLAUDE.md` met een pull request die Jonas goedkeurt. Begin met Wifi checker. Aangepaste regels blijven in het project.
4. Pas daarna `scripts/uitrol.py` en de wekelijkse controle aan. Anders zetten die de kopieën terug.

Haal geen kopieën weg voor stap 1 en 2 werken. De geplande taken zien anders de regels niet meer.

## Wat in elk project blijft

- hooks, geblokkeerde acties en `.mcp.json`
- de lijst met plugins in `.claude/settings.json`
- de skill `vault-bijwerken` en de vaultmap
- de eigen werkafspraken en aangepaste basisregels
