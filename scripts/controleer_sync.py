#!/usr/bin/env python3
"""Controleert of superprompt.md nog gelijk loopt met zijn bronnen.

Gebruik: python3 scripts/controleer_sync.py [map met de promptbestanden]

- Het Fable-blok in superprompt.md moet letterlijk dat van fable-prompt.md zijn.
- Stap 3 tot 5 van superprompt.md moeten stap 1 tot 3 van setup-prompt.md zijn.

Eindigt met code 1 en toont het verschil als iets niet klopt. Wijzigt niets.
"""
import difflib
import re
import sys
from pathlib import Path

FABLE_START = "Instructions for Fable 5.2:"
STAPPEN = {1: 3, 2: 4, 3: 5}  # stap in setup-prompt.md: stap in superprompt.md


class Opbouwfout(Exception):
    pass


def prompt(bron, naam):
    """De tekst van het enige codeblok in het bestand."""
    blokken = re.findall(r"^```\n(.*?)^```$", (bron / naam).read_text(encoding="utf-8"), re.S | re.M)
    if len(blokken) != 1:
        raise Opbouwfout(f"{naam}: 1 codeblok met de prompt verwacht, {len(blokken)} gevonden")
    return blokken[0].strip()


def stap(tekst, nummer, naam):
    """De tekst van een genummerde stap, zonder het nummer."""
    m = re.search(rf"^{nummer}\. (.*?)(?=^\d+\. |\Z)", tekst, re.S | re.M)
    if not m:
        raise Opbouwfout(f"{naam}: stap {nummer} niet gevonden")
    return m[1].strip()


def vergelijk(bron):
    """Geeft per deel: naam van de bron, naam in de superprompt, en beide teksten."""
    superprompt = prompt(bron, "superprompt.md")
    _, start, rest = stap(superprompt, 1, "superprompt.md").partition(FABLE_START)
    if not start:
        raise Opbouwfout(f'superprompt.md: "{FABLE_START}" niet gevonden in stap 1')
    yield "fable-prompt.md", "superprompt.md stap 1", prompt(bron, "fable-prompt.md"), start + rest

    setup = prompt(bron, "setup-prompt.md")
    for van, naar in STAPPEN.items():
        yield (f"setup-prompt.md stap {van}", f"superprompt.md stap {naar}",
               stap(setup, van, "setup-prompt.md"), stap(superprompt, naar, "superprompt.md"))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    bron = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    fout = False
    try:
        for a, b, tekst_a, tekst_b in vergelijk(bron):
            if tekst_a == tekst_b:
                print(f"ok: {b} is gelijk aan {a}")
                continue
            fout = True
            print(f"VERSCHIL: {b} is niet gelijk aan {a}")
            print("\n".join(difflib.unified_diff(tekst_a.splitlines(), tekst_b.splitlines(), a, b, lineterm="", n=0)))
    except (Opbouwfout, OSError) as e:
        fout = True
        print(f"FOUT: {e}")
    if fout:
        print("\nZet de twee gelijk in dezelfde pull request en pas de datums onder "
              '"Gelijk houden met de bronnen" in superprompt.md aan.')
    return int(fout)


if __name__ == "__main__":
    sys.exit(main())
