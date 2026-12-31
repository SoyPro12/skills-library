#!/usr/bin/env python3
"""Brengt een project-repo gelijk met superprompt.md.

Gebruik: python3 scripts/uitrol.py <pad naar repo> [--map "<projectmap in de vault>"] [--check]

Alles komt uit superprompt.md, zodat er maar een bron is. Het script regelt:
- .claude/settings.json: plugins, marketplaces en modelSettings (vult aan, verwijdert niets)
- .mcp.json: haalt Playwright MCP eruit, want de Playwright CLI vervangt die
- CLAUDE.md: de werkinstructies (voor elk model en voor Fable), ontbrekende regels onder "Basis-skills" en aanvullingen op bestaande regels, de korte vault-sectie
- CLAUDE.md: de sectie "Research library" (een eigen sectie van het project blijft staan)
- .claude/skills/vault-bijwerken/SKILL.md (maakt hem als hij ontbreekt en neemt eigen vault-regels over)
Het meldt wat met de hand moet, zoals skills die `npx skills` installeert.
--check wijzigt niets en eindigt met code 1 als er iets ontbreekt.
"""
import argparse, json, re, sys
from pathlib import Path

SP = (Path(__file__).resolve().parent.parent / "superprompt.md").read_text(encoding="utf-8")
VAULT = r"C:\Users\jonas\Obsidian Vault\Obsidian Vault"
# Staat dit in een CLAUDE.md, dan koos Jonas daar andere werkinstructies en blijft het script ervan af.
EIGEN = "<!-- uitrol: eigen werkinstructies -->"
WSL = "/mnt/c/Users/jonas/Obsidian Vault/Obsidian Vault"

ap = argparse.ArgumentParser()
ap.add_argument("repo", type=Path)
ap.add_argument("--map")
ap.add_argument("--check", action="store_true")
a = ap.parse_args()
klaar, hand, let_op = [], [], []


def deel(begin, eind):
    i = SP.index(begin)
    return SP[i:SP.index(eind, i)]


def lees(pad):
    p = a.repo / pad
    return p.read_text(encoding="utf-8") if p.exists() else ""


def schrijf(pad, tekst, wat):
    if tekst == lees(pad):
        return
    klaar.append(f"{pad}: {wat}")
    if not a.check:
        p = a.repo / pad
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(tekst, encoding="utf-8", newline="\n")


def schrijf_json(pad, data, oud, wat):
    if data != oud:
        schrijf(pad, json.dumps(data, indent=2, ensure_ascii=False) + "\n", wat)


algemeen = deel("For every model:", "\n\nInstructions for Fable").split("\n", 1)[1].strip()
fable = deel("Instructions for Fable", "\n\n2. Zet de regels").strip()
installatie = deel("4. Installeer", "5. Voeg aan CLAUDE.md")
regels = {}
for r in re.findall(r"(?m)^   - (.+)$", deel("5. Voeg aan CLAUDE.md", "6. Wacht")):
    naam, tekst = r.split(":", 1)
    regels[naam.split(" / ")[0].strip()] = f"- **{naam.strip()}**:{tekst}"

# Instellingen en MCP
mcp_tekst = lees(".mcp.json")
mcp = json.loads(mcp_tekst or "{}")
oud = json.loads(lees(".claude/settings.json") or "{}")
nieuw = json.loads(json.dumps(oud))
for regel in installatie.splitlines():
    m = re.search(r"plugin install (([\w-]+)@([\w-]+))", regel)
    if not m:
        continue
    plugin, naam, markt = m.groups()
    if naam in mcp.get("mcpServers", {}):
        continue  # staat er al als MCP-server
    nieuw.setdefault("enabledPlugins", {}).setdefault(plugin, True)
    bron = re.search(r"marketplace add (\S+)", regel)
    if bron:
        nieuw.setdefault("extraKnownMarketplaces", {}).setdefault(
            markt, {"source": {"source": "github", "repo": bron[1]}})
m = re.search(r'`"modelSettings": (\{.*\})`', SP)
for model, inst in json.loads(m[1]).items():
    nieuw.setdefault("modelSettings", {}).setdefault(model, {}).update(inst)
schrijf_json(".claude/settings.json", nieuw, oud, "plugins en effort")

if "@playwright/mcp" in json.dumps(mcp.get("mcpServers", {}).get("playwright", {})):
    n = json.loads(json.dumps(mcp))
    del n["mcpServers"]["playwright"]
    schrijf_json(".mcp.json", n, mcp, "Playwright MCP eruit")

for skill in re.findall(r"--skill ([\w-]+)", installatie) + ["playwright-cli"]:
    if not (a.repo / ".claude/skills" / skill / "SKILL.md").exists():
        hand.append(f"skill {skill} ontbreekt (installeer met het commando uit superprompt.md)")

# CLAUDE.md
c = lees("CLAUDE.md")
if not c:
    sys.exit("Geen CLAUDE.md: maak die eerst aan met een korte beschrijving van het project.")
blok = re.search(r"Instructions for Fable.*?(?=\n```)", c, re.S)
twee_blokken = f"Voor elk model:\n\n```\n{algemeen}\n```\n\nAlleen voor Fable 5.2:\n\n```\n{fable}\n```"
if EIGEN in c:
    let_op.append("CLAUDE.md: eigen werkinstructies, niet aangepast. Kijk zelf of er iets nieuws in moet")
elif blok:
    kop = re.search(r"(?m)^Voor elk model:$", c[:blok.start()])
    algemeen_blok = re.compile(r"\n\n```\n(.*?)\n```", re.S).match(c, kop.end()) if kop else None
    c = c[:blok.start()] + fable + c[blok.end():]
    if algemeen_blok:
        c = c[:algemeen_blok.start(1)] + algemeen + c[algemeen_blok.end(1):]
    elif kop:
        let_op.append("CLAUDE.md: eigen tekst onder \"Voor elk model\", niet aangepast. Kijk zelf of er iets nieuws in moet")
    else:  # oude indeling: alles in een Fable-blok
        c = c.replace("```\n" + fable + "\n```", twee_blokken, 1)
        c = c.replace("## Werkinstructies (Fable 5.2)", "## Werkinstructies", 1)
else:
    c = c.rstrip() + "\n\n## Werkinstructies\n\nLetterlijk uit `fable-prompt.md` in skills-library. " \
        "Pas de tekst niet aan; wijzigingen gebeuren daar.\n\n" + twee_blokken + "\n"

if not re.search(r"(?i)basis-skills", c) and len([n for n in regels if n.lower() in c.lower()]) < 5:
    c = c.rstrip() + "\n\n## Basis-skills\n"
voor_jonas = lambda t: t.replace("Vraag mij", "Vraag Jonas").replace("zonder mijn ja", "zonder Jonas' ja").replace("chatantwoorden aan mij", "chatantwoorden aan Jonas")
# Aanvulling op een regel die het project al heeft: (skill, herkenning, begin van de aanvulling)
for naam, herkenning, begin in [("Playwright", "`playwright-cli`", "Gebruik daarvoor de skill"),
                                ("claude-code-setup", "/doctor prompt-audit", "Vraag mij dan ook")]:
    regel = re.search(rf"(?m)^- (\*\*)?{naam}(\*\*)?:.*$", c)
    if herkenning in c or naam.lower() not in c.lower():
        continue
    if regel:
        extra = regels[naam][regels[naam].index(begin):]
        c = c[:regel.end()].rstrip() + " " + voor_jonas(extra) + c[regel.end():]
    else:
        hand.append(f"vul de tekst over {naam} aan (zie superprompt.md stap 5)")
for naam, regel in regels.items():
    regel = voor_jonas(regel)
    if naam.lower() in c.lower():
        continue
    kop = re.search(r"(?m)^(#+) Basis-skills.*$", c)
    if not kop:
        hand.append(f"regel voor {naam} ontbreekt en er is geen sectie Basis-skills")
        continue
    volgende = re.search(r"(?m)^#", c[kop.end():])
    eind = kop.end() + volgende.start() if volgende else len(c)
    c = c[:eind].rstrip() + ("\n" if c[:eind].rstrip().endswith("- ") or re.search(r"(?m)^- .*\Z", c[:eind].rstrip()) else "\n\n") \
        + regel + "\n" + ("\n" + c[eind:] if volgende else "")

# Vault: korte sectie in CLAUDE.md, werkwijze in de skill
SKILL = ".claude/skills/vault-bijwerken/SKILL.md"
stap11 = deel("11. Leg de werkwijze", "DEEL 4")
deel_a, deel_b = stap11.split("\n   b. ")
omschrijving = re.search(r'`description`: "([^"]+)"', deel_a)[1]
punten = lambda t: re.findall(r"(?m)^   - (.+)$", t)
if not lees(SKILL):
    sectie = re.search(r"(?ms)^#+ Obsidian-vault bijhouden[^\n]*\n(.*?)(?=^#|\Z)", c)
    oude = re.findall(r"(?m)^- (.+)$", sectie[1]) if sectie else []
    kort = punten(deel_b)
    if oude:
        pad_regel, af = oude[0], [r for r in oude if r.startswith("Een taak is pas af")]
        rest = [r for r in oude[1:] if r not in af]
        extra = [r for r in rest if r.startswith("Zet in de vault")]  # privacyregels blijven ook in CLAUDE.md
    elif a.map:
        pad_regel = kort[0].replace("`<pad naar projectmap in de vault>`",
                                    f"`{VAULT}\\{a.map}\\` (in WSL: `{WSL}/{a.map}/`)")
        rest, extra = punten(deel_a)[1:], []
    else:
        sys.exit('Geen vault-sectie: geef de projectmap mee met --map "<map>".')
    pad = pad_regel.split(" Lees bij de start")[0]
    stappen = "\n".join(f"- {r}" for r in [pad] + rest)
    schrijf(SKILL, f"---\nname: vault-bijwerken\ndescription: {omschrijving}\n---\n\n# Vault bijwerken\n\n{stappen}\n", "nieuw")
    nieuwe = "\n".join(f"- {r}" for r in [pad_regel] + kort[1:3] + extra + kort[3:])
    if sectie:
        c = c[:sectie.start(1)] + "\n" + nieuwe + "\n" + ("\n" if c[sectie.end():] else "") + c[sectie.end():]
    else:
        c = c.rstrip() + "\n\n## Obsidian-vault bijhouden\n\n" + nieuwe + "\n"
c = c.replace("mijn vaste opdracht", "Jonas' vaste opdracht").replace("overschrijf mijn eigen tekst", "overschrijf Jonas' eigen tekst")
c = c.replace("in mijn Obsidian-vault", "in Jonas' Obsidian-vault").replace("voor mijn Obsidian-vault", "voor Jonas' Obsidian-vault")
c = c.replace("zonder mijn ja", "zonder Jonas' ja").replace("Toon mij de beste", "Toon Jonas de beste")

# Onderzoeksbibliotheek: letterlijk; research-agent heeft een eigen sectie en houdt die
bibliotheek = deel("## Research library", "AFSLUITEN").strip()
sectie = re.search(r"(?ms)^#+ Research library[^\n]*\n.*?(?=^#|\Z)", c)
if not sectie:
    c = c.rstrip() + "\n\n" + bibliotheek + "\n"
elif "Earlier research is in the public repository" in sectie[0]:
    c = c[:sectie.start()] + bibliotheek + "\n" + ("\n" if c[sectie.end():] else "") + c[sectie.end():]
schrijf("CLAUDE.md", c, "werkinstructies, basis-skills, vault en onderzoeksbibliotheek")

if ".claude/settings.local.json" not in lees(".gitignore"):
    schrijf(".gitignore", (lees(".gitignore").rstrip() + "\n.claude/settings.local.json\n").lstrip(), "lokale instellingen")

for k in klaar:
    print(("ontbreekt  " if a.check else "bijgewerkt ") + k)
for n in let_op:
    print("let op     " + n)
for h in hand:
    print("met de hand " + h)
if not klaar and not hand:
    print("al gelijk met de superprompt")
sys.exit(1 if a.check and (klaar or hand) else 0)
