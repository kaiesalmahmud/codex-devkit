from pathlib import Path
import tempfile
import unittest

from scripts.validate import check_links, check_skill


class ValidationTests(unittest.TestCase):
    def test_local_links_and_fragments(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            page = root / "README.md"
            (root / "guide.md").write_text("# Quick start\n")
            page.write_text("[Guide](guide.md#quick-start)")
            self.assertEqual(check_links(page, root), 1)
            for link in ("guide.md#missing", "missing.md", "../"):
                page.write_text(f"[Guide]({link})")
                with self.assertRaises(ValueError):
                    check_links(page, root)

    def test_wrong_prompt_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp) / "sample"
            (folder / "agents").mkdir(parents=True)
            (folder / "SKILL.md").write_text("---\nname: sample\ndescription: Example\n---\nRun this")
            (folder / "agents/openai.yaml").write_text(
                "interface:\n  display_name: Sample\n  short_description: Sample skill\n"
                "  default_prompt: Use $sample-other to do this\n"
            )
            with self.assertRaisesRegex(ValueError, "Default prompt"):
                check_skill(folder)
