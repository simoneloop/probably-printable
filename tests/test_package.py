import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/probably-printable"


class Package(unittest.TestCase):
    def test_single_checklist(self):
        instruction = SKILL / "SKILL.md"
        self.assertEqual(list(SKILL.rglob("*.md")), [instruction])
        text = instruction.read_text(encoding="utf8")
        groups = re.split(r"^## \d+\. .+$", text, flags=re.MULTILINE)[1:]
        self.assertEqual([g.count("\n- ") for g in groups], [9, 8, 8, 9, 7, 10, 8, 10])

    def test_package_links(self):
        for path in (SKILL / "SKILL.md", ROOT / "README.md"):
            text = path.read_text(encoding="utf8")
            self.assertNotIn(chr(0xfffd), text)
            for link in re.findall(r"\]\(([^)]+)\)", text):
                if link.startswith(("https://", "http://", "#")):
                    continue
                dest = (path.parent / link.split("#")[0]).resolve()
                self.assertTrue(dest.is_relative_to(path.parent) and dest.exists(), link)

    def test_identity(self):
        manifest = json.loads((ROOT / "plugin.json").read_text())
        self.assertEqual(manifest["name"], SKILL.name)
        self.assertIn("name: "+SKILL.name, (SKILL/"SKILL.md").read_text(encoding="utf8"))
        self.assertIn("$"+SKILL.name, (SKILL/"agents/openai.yaml").read_text(encoding="utf8"))
