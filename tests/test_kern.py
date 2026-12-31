"""kern.md bevat dezelfde regels als fable-prompt.md en superprompt.md."""
import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


def lees(naam):
    return (REPO / naam).read_text(encoding="utf-8")


def voor_jonas(tekst):
    """De superprompt is door Jonas geschreven ("mijn ja"); kern.md spreekt over hem."""
    for oud, nieuw in [("Vraag mij", "Vraag Jonas"), ("Toon mij", "Toon Jonas"), ("zonder mijn ja", "zonder Jonas' ja"),
                       ("chatantwoorden aan mij", "chatantwoorden aan Jonas"), ("mijn Obsidian-vault", "Jonas' Obsidian-vault")]:
        tekst = tekst.replace(oud, nieuw)
    return tekst


class KernTest(unittest.TestCase):
    def setUp(self):
        self.kern = lees("kern.md")

    def test_werkinstructies_staan_er_letterlijk_in(self):
        prompt = re.search(r"(?ms)^```\n(.*?)^```$", lees("fable-prompt.md"))[1]
        algemeen, fable = prompt.strip().split("\n\n")
        self.assertIn("```\n" + algemeen.split("\n", 1)[1] + "\n```", self.kern)
        self.assertIn("```\n" + fable + "\n```", self.kern)

    def test_basis_skills_zijn_die_van_de_superprompt(self):
        superprompt = lees("superprompt.md")
        begin = superprompt.index("5. Voeg aan CLAUDE.md")
        stap = superprompt[begin:superprompt.index("\n6. ", begin)]
        verwacht = [voor_jonas(r) for r in re.findall(r"(?m)^   - (.+)$", stap)]
        sectie = re.search(r"(?ms)^## Basis-skills\n(.*?)(?=^## |\Z)", self.kern)[1]
        self.assertTrue(verwacht)
        self.assertEqual([r.replace("**", "") for r in re.findall(r"(?m)^- (.+)$", sectie)], verwacht)

    def test_onderzoeksbibliotheek_staat_er_letterlijk_in(self):
        superprompt = lees("superprompt.md")
        begin = superprompt.index("## Research library")
        self.assertIn(superprompt[begin:superprompt.index("AFSLUITEN", begin)].strip(), self.kern)

    def test_geen_vaultmap(self):
        """Een vaste map hier zou notities van elk project in dezelfde map zetten."""
        self.assertNotIn("Obsidian Vault\\", self.kern)


if __name__ == "__main__":
    unittest.main()
