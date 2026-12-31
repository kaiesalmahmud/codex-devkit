"""Run with python -B -m unittest discover -s tests."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "install-skills.py"


class InstallSkillsTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name) / "existing project"
        self.repo.mkdir()
        subprocess.run(["git", "init", "-q", str(self.repo)], check=True)
        self.skills = self.repo / ".agents" / "skills"

    def run_cli(self, *args, success=True):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), str(self.repo), *args],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode == 0, success, result.stderr)

    def test_preview_then_install(self):
        self.run_cli()
        self.assertFalse(self.skills.parent.exists())
        self.run_cli("--apply")
        for name in ("project-guide", "project-audit", "project-kickoff", "verify-feature"):
            for filename in ("SKILL.md", "agents/openai.yaml"):
                src = ROOT / ".agents" / "skills" / name / filename
                self.assertEqual((self.skills / name / filename).read_bytes(), src.read_bytes())

    def test_preserve_custom_files_and_repeat(self):
        guide = self.skills / "project-guide"
        guide.mkdir(parents=True)
        files = [guide / "SKILL.md", self.repo / "README.md", self.repo / "AGENTS.md"]
        for f in files:
            f.write_text("custom")
        self.run_cli("--apply")
        self.assertTrue((self.skills / "project-audit" / "SKILL.md").exists())
        self.assertFalse((guide / "agents").exists())
        audit = self.skills / "project-audit" / "SKILL.md"
        audit.write_text("edited")
        self.run_cli("--apply")
        self.assertEqual(audit.read_text(), "edited")
        for f in files:
            self.assertEqual(f.read_text(), "custom")

    def test_reject_non_repository(self):
        self.repo = self.repo.parent
        self.run_cli("--apply", success=False)
        self.assertFalse((self.repo / ".agents").exists())

    def test_reject_conflicting_parent(self):
        self.skills.parent.write_text("existing file")
        self.run_cli("--apply", success=False)
        self.assertEqual(self.skills.parent.read_text(), "existing file")
