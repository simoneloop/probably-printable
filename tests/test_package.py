import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/probably-printable"


class Package(unittest.TestCase):
    def test_installed_references(self):
        pending = [SKILL / "SKILL.md"]
        seen = set()
        while pending:
            path = pending.pop()
            if path in seen:
                continue
            seen.add(path)
            text = path.read_text(encoding="utf8")
            self.assertNotIn(chr(0xfffd), text)
            for link in re.findall(r"\]\(([^)]+)\)", text):
                if link.startswith(("https://", "http://", "#")):
                    continue
                dest = (path.parent / link.split("#")[0]).resolve()
                self.assertTrue(dest.is_relative_to(SKILL) and dest.is_file(), link)
                if dest.suffix == ".md":
                    pending.append(dest)
        self.assertEqual(seen - {SKILL / "SKILL.md"}, set((SKILL / "references").glob("*.md")))

    def test_identity(self):
        manifest = json.loads((ROOT / "plugin.json").read_text())
        self.assertEqual(manifest["name"], SKILL.name)
        self.assertIn("name: "+SKILL.name, (SKILL/"SKILL.md").read_text(encoding="utf8"))
        self.assertIn("$"+SKILL.name, (SKILL/"agents/openai.yaml").read_text(encoding="utf8"))
