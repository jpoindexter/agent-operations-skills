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
        self.assertGreaterEqual(len(names), 133)
        self.assertIn(f"{len(names)} practical procedures", (ROOT / "README.md").read_text())
        self.assertEqual(names, set(re.findall(r"skills/(aops-[a-z-]+)/", (ROOT / "README.md").read_text())))
        self.assertEqual(names, set(re.findall(r"skills/(aops-[a-z-]+)/", (ROOT / "notes/coverage.md").read_text())))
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

    def test_chapter_index(self):
        sections = (ROOT / "notes/coverage.md").read_text().split("\n## ")[1:]
        self.assertEqual(len(sections), 2)
        for section, total in zip(sections, (15, 22)):
            author = section.splitlines()[0]
            rows = re.findall(r"^\| (\w+) \| (\d+)–(\d+) \| (.*)$", section, re.M)
            self.assertEqual([int(ch) for ch, *_ in rows if ch.isdigit()], list(range(1, total + 1)))
            if total == 22:
                self.assertEqual([(key, lo, hi) for key, lo, hi, _ in rows[total:]],
                                 [("Conclusion", "301", "304"), ("A", "305", "308"), ("B", "309", "337")])
            for chapter, lo, hi, links in rows:
                jobs = re.findall(r"skills/(aops-[a-z-]+)/", links)
                self.assertTrue(jobs, chapter)
                self.assertEqual(len(jobs), len(set(jobs)))
                for job in jobs:
                    text = (SKILLS / job / "SKILL.md").read_text()
                    spans = re.findall(re.escape(author) + r", PDF pp\. (\d+)–(\d+)", text)
                    self.assertTrue(any(int(a) <= int(hi) and int(b) >= int(lo) for a, b in spans),
                                    (author, chapter, job))

    def test_lookup(self):
        for phrase, target in [("EVENT source", "wake"), ("refund-nonsense", None),
                               ("prompt revisions", "prompt-regression")]:
            result = self.run_script(RUN, "--find", phrase, success=bool(target))
            if target:
                self.assertIn(target, [row.split()[0] for row in result.splitlines()])
        self.run_script(RUN, "--find", " ", success=False)
        self.run_script(RUN, "--find", "source", "--studio", success=False)
        for key in ["aops-verify", "$aops-verify", "verify"]:
            self.assertEqual(json.loads(self.run_script(RUN, key, "--studio"))["id"], "aops-verify")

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
        self.assertEqual(len(list(folder.iterdir())), 1 + len(list(SKILLS.glob("aops-*"))))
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
