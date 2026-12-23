---
name: vault-bijwerken
description: Werk de projectnotities in de Obsidian-vault bij. Gebruik dit telkens als een taak af is, een PR geopend of gemerged is, er een beslissing valt of de architectuur verandert, en bij de start van een laptop-sessie als er bestanden in vault-updates/ staan.
---

# Vault bijwerken

- De projectnotities staan in `C:\Users\jonas\Obsidian Vault\Obsidian Vault\Skills\` (in WSL: `/mnt/c/Users/jonas/Obsidian Vault/Obsidian Vault/Skills/`).
- Maak een ingang in `Logboek.md`, een ingang in `Beslissingen.md` als er iets beslist is, werk de status en open punten in de hub bij, en `Architectuur.md` bij een structurele wijziging. Zet `bijgewerkt` in de properties op vandaag.
- Gebruik daarvoor claude-obsidian waar het kan (`/claude-obsidian:save` voor een beslissing of inzicht, `/claude-obsidian:wiki-ingest` voor bronnen en onderzoek, `/claude-obsidian:wiki-query` om eerst te kijken wat de vault al weet). Kan het niet schrijven (gewoon Windows), schrijf dan rechtstreeks Markdown volgens obsidian-skills.
- Bereik je de vault niet (cloud-sessie, ander toestel), schrijf de update dan als `vault-updates/JJJJ-MM-DD-<onderwerp>.md` in de repo en commit hem mee. De eerstvolgende sessie op mijn laptop verwerkt alles in `vault-updates/` in de vault en verwijdert die bestanden daarna.
- Schrijf alleen in de projectmap van dit project. Raak `.obsidian/` en mijn andere notities niet aan. Heb ik een notitie zelf aangepast, vul dan aan en overschrijf mijn tekst niet.
- Draai `/claude-obsidian:wiki-lint` op de projectmap bij elke mijlpaal (of minstens om de paar weken) en herstel dode links en wezen in de projectmap.
