"""Tests voor scripts/uitrol.py"""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SCRIPT = REPO / "scripts" / "uitrol.py"
TEKST = """## Research library
Earlier research is in the public repository SoyPro12/research-agent. Before you research a topic,
compare tools or choose an architecture, read its index:
https://raw.githubusercontent.com/SoyPro12/research-agent/main/INDEX.md
Open the files the index lists (same base URL plus the path) and build on them instead of repeating
the work. Check the date of a report before relying on it. The library is read-only from here: new
research is requested in the Research Agent project."""


class UitrolTest(unittest.TestCase):
    def setUp(self):
        self.repo = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.repo)
        self.md = self.repo / "CLAUDE.md"

    def draai(self, begin, *opties):
        self.md.write_text(begin, encoding="utf-8")
        subprocess.run([sys.executable, str(SCRIPT), str(self.repo), "--map", "Test", *opties],
                       capture_output=True, check=not opties)
        return self.md.read_text(encoding="utf-8")


class ResearchLibraryTest(UitrolTest):
    def test_tekst_van_jonas_staat_letterlijk_in_superprompt(self):
        self.assertIn(TEKST, (REPO / "superprompt.md").read_text(encoding="utf-8"))

    def test_nieuw_project_krijgt_de_sectie_een_keer(self):
        eerste = self.draai("# Test\n")
        self.assertEqual(eerste.count(TEKST), 1)
        self.assertEqual(self.draai(eerste), eerste)

    def test_oude_tekst_wordt_vervangen_en_de_rest_blijft(self):
        oud = TEKST.replace("Check the date", "Look at the date")
        uit = self.draai(f"# Test\n\n{oud}\n\n## Daarna\n\nBlijft staan.\n")
        self.assertEqual(uit.count("## Research library"), 1)
        self.assertIn(TEKST + "\n\n## Daarna\n\nBlijft staan.\n", uit)

    def test_eigen_sectie_van_research_agent_blijft(self):
        eigen = "# Research library\n- This repository is where the research lives.\n"
        uit = self.draai(f"# Test\n\n{eigen}")
        self.assertIn(eigen, uit)
        self.assertNotIn("Earlier research is in the public repository", uit)

    def test_check_wijzigt_niets(self):
        self.assertEqual(self.draai("# Test\n", "--check"), "# Test\n")


class BasisSkillsTest(UitrolTest):
    """Playwright CLI in plaats van MCP, en aanvullingen op bestaande regels."""

    def test_playwright_mcp_gaat_eruit_en_andere_servers_blijven(self):
        mcp = self.repo / ".mcp.json"
        mcp.write_text(json.dumps({"mcpServers": {
            "playwright": {"command": "npx", "args": ["@playwright/mcp@latest"]},
            "unreal-mcp": {"type": "http", "url": "http://127.0.0.1:8000/mcp"}}}), encoding="utf-8")
        self.draai("# Test\n")
        self.assertEqual(list(json.loads(mcp.read_text(encoding="utf-8"))["mcpServers"]), ["unreal-mcp"])

    def test_bestaande_regels_worden_aangevuld_en_blijven_staan(self):
        eerste = self.draai("# Test\n\n## Basis-skills\n\n- **Playwright**: eigen tekst.\n"
                            "- **claude-code-setup**: al gedraaid.\n\n## Daarna\n")
        self.assertIn("- **Playwright**: eigen tekst. Gebruik daarvoor de skill `playwright-cli`.", eerste)
        self.assertIn("- **claude-code-setup**: al gedraaid. Vraag Jonas dan ook om `/doctor prompt-audit`", eerste)
        self.assertEqual(eerste.count("- **plugins op een nieuw toestel**:"), 1)
        self.assertNotIn("Vraag mij", eerste)
        self.assertEqual(self.draai(eerste), eerste)


if __name__ == "__main__":
    unittest.main()
