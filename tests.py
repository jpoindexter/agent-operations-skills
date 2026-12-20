"""Offline checks for the package, CLI and link ownership."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent
SKILLS = ROOT / "skills"
RUN = SKILLS / "agent-ops/scripts/run.py"


class BundleTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name) / "Example home"

    def run_script(self, file, *args, success=True):
        result = subprocess.run([sys.executable, file, *args], cwd=self.home.parent,
                                env=dict(os.environ, CODEX_HOME=str(self.home)),
                                capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result.stdout

    def test_procedures(self):
        route = (SKILLS / "agent-ops/SKILL.md").read_text()
        names = {path.name for path in SKILLS.glob("aops-*")}
        self.assertEqual(len(names), 30)
        self.assertEqual(names, set(re.findall(r"\$(aops-[a-z-]+)", route)))
        listing = self.run_script(RUN).splitlines()
        self.assertEqual({"aops-" + row.split()[0] for row in listing}, names)
        for name in sorted(names):
            with self.subTest(name=name):
                slug = name[5:]
                original = (SKILLS / name / "SKILL.md").read_text()
                self.assertEqual(self.run_script(RUN, slug).strip(), original.strip())
                card = json.loads(self.run_script(RUN, slug, "--studio"))
                self.assertEqual(card["id"], name)
                self.assertTrue(all(card.values()))
                self.assertTrue(all(step in original for step in card["design_checks"]))
                self.assertIn(card["return"], original)
                refs = re.findall(r"(Dibia|Gulli & Nawalgaria), PDF pp. (\d+)–(\d+)", card["sources"])
                self.assertTrue(refs)
                for author, start, end in refs:
                    self.assertTrue(1 <= int(start) <= int(end) <= (400 if author == "Dibia" else 340))

    def test_invalid_input(self):
        for arg in ("../install.py", "unknown", "--studio"):
            self.assertEqual(self.run_script(RUN, arg, success=False), "")

    def test_links(self):
        for f in ROOT.rglob("*.md"):
            for target in re.findall(r"\]\(([^)]+)\)", f.read_text()):
                if not target.startswith("https://"):
                    resolved = (f.parent / target).resolve()
                    self.assertTrue(resolved.is_relative_to(ROOT) and resolved.is_file(), target)

    def test_install_and_recovery(self):
        install = ROOT / "install.py"
        folder = self.home / "skills"
        self.run_script(install, "--dry-run")
        self.assertFalse(folder.exists())
        folder.mkdir(parents=True)
        collision = folder / "aops-verify"
        collision.write_text("owner file")
        self.run_script(install, success=False)
        self.assertEqual(list(folder.iterdir()), [collision])
        self.assertEqual(collision.read_text(), "owner file")
        collision.unlink()
        self.run_script(install)
        self.assertIn("0 skill links changed", self.run_script(install))
        self.assertEqual(len(list(folder.iterdir())), 31)
        for entry in folder.iterdir():
            self.assertEqual(entry.resolve(), SKILLS / entry.name)
        self.assertIn("aops-repair", self.run_script(folder / "agent-ops/scripts/run.py", "repair", "--studio"))
        collision.unlink()
        collision.symlink_to(folder / "other")
        self.run_script(install, "--remove")
        self.assertEqual(list(folder.iterdir()), [collision])
        self.assertTrue(collision.is_symlink())


if __name__ == "__main__":
    unittest.main(verbosity=2)
