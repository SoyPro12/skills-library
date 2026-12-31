# Projectprofielen

Korte omschrijving per project, om voorstellen te matchen. Nieuwe projecten worden hier toegevoegd zodra ze opduiken.

## KitchenAid
- **Wat**: Nederlandstalige webapp (je-vorm) om je keuken te beheren, gedeeld per huishouden. Tabbladen: Voorstellen (recepten op basis van voorraad + smaakprofiel, weekplanner → boodschappenlijst), Voorraad (houdbaarheid, "over de datum"), Boodschappen (gedeeld, hoeveelheden/stukgewichten), Recepten (600+, eigen recepten, kookmodus met timers), Geschiedenis en Profiel.
- **Stack**: Cloudflare + Supabase (Edge Function voor AI-suggesties, limiet per huishouden). Stijl "Modern minimaal". Merge naar main = automatisch live.
- **Repo**: Wazig-be/kitchenaid (sinds 2026-12-14; daarvoor SoyPro12/kitchenaid), plus Obsidian-vault voor ideeën en planning.
- **Al in gebruik**: MCP Supabase (read-only) en Cloudflare; skills feature-dev, pr-review-toolkit, claude-security, engineering, frontend-design, design, claude-code-setup, `/new-migration`, `/new-ingredient-tag` en `/wrap-up` (eigen skills), Context7, shadcn (officiële skill, sinds 2026-12-14; nog geen shadcn-componenten in de app). Hooks: Stop-hook voor lint/tests, blokkade op bewerken van gemergede migraties.
- **Niet relevant**: Vercel, small-business.
- **Open noden**: een subagent die migraties nakijkt.
- **Goede matches om naar te zoeken**: Supabase/Postgres-migratie-skills, Cloudflare-skills, UI/animatie voor een minimale stijl, Nederlandse copy, recepten/voeding-data, testen en review, Obsidian-planning.

## Research agent
- **Wat**: herbruikbare onderzoeksagent: `/research <onderwerp>` schrijft een rapport met bronnen naar `topics/<slug>/`. De "engine" (skill `research`, subagent `researcher`, map `engine/`) wordt verbeterd via `/upgrade-engine`, met een onbewaakte upgrade-ronde die een PR opent.
- **Stack**: Claude Code-skills en -agents, PowerShell-scripts (Windows PowerShell 5.1, pure ASCII), GitHub Actions op Windows (`check.yml`).
- **Repo**: SoyPro12/research-agent (publiek).
- **Al in gebruik**: eigen skills `research` en `upgrade-engine`; geen plugins op projectniveau.
- **Goede matches om naar te zoeken**: deep-research- en citatie-skills, web-scraping/zoek-MCP's (bv. Firecrawl, Exa), bronnencontrole en fact-checking, eval-/meetskills voor agents, Obsidian-export van rapporten.

## Voedselverspilling zorgcentrum
- **Wat**: voorstel en werkend prototype om tekorten en voedselverspilling op de afdelingen van een zorgcentrum te verminderen, voor de directie en/of Care Solutions. Gebruikers zijn zorgmedewerkers, vaak anderstalig: visuele, eenvoudige en meertalige UI, op tabletformaat. Alleen fictieve bewoners (GDPR).
- **Stack**: Vite + React + TypeScript, Vitest, Playwright (e2e), Prettier. Nog geen CI-workflows.
- **Repo**: SoyPro12/voedselverspilling-zorgcentrum (privé). Fable 5.2 is daar het standaardmodel.
- **Al in gebruik**: basislijst (planning-with-files, agent-skills, claude-mem, Playwright, Humanizer, obsidian-skills, skill-creator, claude-code-setup); eigen skills `fictieve-bewoners` en `vragenlijst-verwerken`.
- **Goede matches om naar te zoeken**: toegankelijkheid en meertalige UI (i18n), tablet-/touch-UI, React-componenten, pitch- en presentatieskills (voorstel voor de directie), FAVV/voedselveiligheid, privacy/GDPR, vragenlijsten verwerken.

## Werkplanning Sarah
- **Wat**: zet een roosterfoto (schermafbeelding met een hele maand) om in items in Sarah's Apple-kalender en zet elke avond haar wekker voor de volgende shift. Een opdracht in Opdrachten (Shortcuts) op de iPhone stuurt de foto naar een kleine dienst die Claude het rooster twee keer laat lezen. Harde regel: nooit gokken, twijfel wordt "onzeker".
- **Stack**: TypeScript, Cloudflare Workers (wrangler), Anthropic SDK, Vitest; GitHub Actions (`tests.yml`, `uitrollen.yml` met handmatige goedkeuring voor productie).
- **Repo**: SoyPro12/werkplanning-sarah (publiek; het adres van de dienst staat niet in git).
- **Al in gebruik**: basislijst plus frontend-design, Context7 (MCP), skill `wrangler`, find-skills; eigen skills `shift-parser-check` en `planning-conventies`.
- **Goede matches om naar te zoeken**: Cloudflare Workers-skills, vision/OCR en tabellen uit afbeeldingen lezen, structured output met Claude, Apple Shortcuts/iOS-automatisering, kalender (ICS/CalDAV), test-driven parsers.

## Wifi checker
- **Wat**: app die offline uitzoekt waarom de wifi of het internet niet werkt, veilige herstelstappen zelf uitvoert en nameet of het hielp, en een verbinding die wel werkt beter helpt maken. Nederlandstalig, voor Jonas' Windows-laptop.
- **Stack**: TypeScript dat Node rechtstreeks uitvoert (geen buildstap, geen pakketten tijdens het draaien), PowerShell en `netsh`, scherm in een eigen Edge-venster, installatiebestand met Inno Setup; GitHub Actions (`Tests`).
- **Repo**: SoyPro12/wifi-checker (publiek; geen netwerknamen, hardware-adressen of wifi-sleutels in git).
- **Al in gebruik**: basislijst plus Context7, Microsoft Learn (MCP) en find-skills; eigen skills `nieuwe-versie` en `vault-bijwerken`, en hooks die privégegevens tegenhouden.
- **Goede matches om naar te zoeken**: Windows-netwerkdiagnose, PowerShell, wifi-metingen en -optimalisatie, desktop-installatie en updates zonder framework, toegankelijke uitleg voor niet-technische gebruikers.

## PC Checker
- **Wat**: zoekt problemen op Jonas' Windows-pc's uit, te beginnen met een geluidsprobleem.
- **Repo**: SoyPro12/pc-checker (privé).
- **Al in gebruik**: basislijst; eigen skill om de geluidsinstellingen uit te lezen (leest alleen).
- **Goede matches om naar te zoeken**: Windows-diagnose, audio en drivers, gebeurtenislogboek, PowerShell.

## Robot Roguelite (werktitel)
- **Wat**: third-person roguelite actiegame in Unreal Engine 5 met freeflow combat (zoals Batman Arkham en de oude Assassin's Creed-games), golven vijanden per arena en een portaal naar het volgende level. Hoofdpersonage is een half kapotte mens die per upgrade meer cyborg wordt (uiterlijk, animatiesets en kracht). Meerdere klassen (ninja, ridder, magiër, gunslinger), een kloon-ability en een eindbaas met transformatie.
- **Stack**: Unreal Engine 5, eerst Blueprints en later C++; Motion Warping, root-motion montages, Linked Anim Layers, Combat Component, Data Assets, later misschien GAS; baked lighting. Animaties uit Mixamo, Fab en Epic's Game Animation Sample.
- **Repo**: SoyPro12/curly-octo-sniffle (publiek), plus Obsidian-vault.
- **Al in gebruik**: basislijst plus claude-obsidian, unreal-mcp (lokale MCP-server in de editor), find-skills; eigen skills `archify`, `archify-pr` en `ue-build-test`.
- **Goede matches om naar te zoeken**: Unreal Engine-skills en -MCP's (Blueprints, C++, animatie, GAS), gamedesign en balancing, 3D-assets, Blender, rigging, retargeting, mocap en animatie (het project maakt modellen met Tripo en zet ze met Blender-scripts om naar FBX; sla dit onderwerp nooit in zijn geheel over), Unreal Automation Tests, performance-profiling, devlogs.
