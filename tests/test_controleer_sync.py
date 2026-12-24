"""Tests voor scripts/controleer_sync.py: python3 -m unittest discover -s tests"""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SCRIPT = REPO / "scripts" / "controleer_sync.py"
BESTANDEN = ("superprompt.md", "setup-prompt.md", "fable-prompt.md")


class SyncTest(unittest.TestCase):
    def setUp(self):
        self.map = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.map)
        for naam in BESTANDEN:
            shutil.copy(REPO / naam, self.map / naam)

    def vervang(self, naam, oud, nieuw):
        pad = self.map / naam
        tekst = pad.read_text(encoding="utf-8")
        self.assertIn(oud, tekst)
        pad.write_text(tekst.replace(oud, nieuw, 1), encoding="utf-8")

    def draai(self):
        r = subprocess.run([sys.executable, str(SCRIPT), str(self.map)],
                           capture_output=True, text=True, encoding="utf-8")
        return r.returncode, r.stdout + r.stderr

    def test_repo_zelf_loopt_gelijk(self):
        code, uit = self.draai()
        self.assertEqual(code, 0, uit)

    def test_gewijzigde_fable_prompt(self):
        self.vervang("fable-prompt.md", "-Effort lv High", "-Effort lv Low")
        code, uit = self.draai()
        self.assertEqual(code, 1)
        self.assertIn("fable-prompt.md", uit)
        self.assertIn("-Effort lv Low", uit)
        self.assertEqual(uit.count("VERSCHIL"), 1, uit)

    def test_extra_regel_in_fable_blok_van_superprompt(self):
        self.vervang("superprompt.md", "-I let you decide when to delegate",
                     "-I let you decide when to delegate\n-Extra")
        self.assertEqual(self.draai()[0], 1)

    def test_nieuwe_skill_alleen_in_setup_prompt(self):
        self.vervang("setup-prompt.md", "   - Humanizer: `claude",
                     "   - nieuw: `installeer nieuw`\n   - Humanizer: `claude")
        code, uit = self.draai()
        self.assertEqual(code, 1)
        self.assertIn("stap 2", uit)
        self.assertIn("installeer nieuw", uit)

    def test_nieuwe_regel_alleen_in_superprompt(self):
        self.vervang("superprompt.md", "   - skill-creator: als een",
                     "   - nieuw: gebruik het.\n   - skill-creator: als een")
        code, uit = self.draai()
        self.assertEqual(code, 1)
        self.assertIn("stap 5", uit)

    def test_eigen_stappen_mogen_verschillen(self):
        self.vervang("setup-prompt.md", "5. Sluit af met", "5. Eindig met")
        self.vervang("superprompt.md", "7. Zoek de vault.", "7. Vind de vault.")
        code, uit = self.draai()
        self.assertEqual(code, 0, uit)

    def test_windows_regeleinden(self):
        pad = self.map / "setup-prompt.md"
        pad.write_bytes(pad.read_bytes().replace(b"\n", b"\r\n"))
        code, uit = self.draai()
        self.assertEqual(code, 0, uit)

    def test_onherkenbare_opbouw_is_een_fout(self):
        self.vervang("superprompt.md", "4. Installeer", "Installeer")
        self.assertEqual(self.draai()[0], 1)
        (self.map / "fable-prompt.md").write_text("leeg", encoding="utf-8")
        self.assertEqual(self.draai()[0], 1)


if __name__ == "__main__":
    unittest.main()
