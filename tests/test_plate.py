import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/probably-printable/scripts/check_plate.py"


class PlateTest(unittest.TestCase):
    def compare(self, other=4, shared=False, target=6, mesh=False, absent=False):
        with tempfile.TemporaryDirectory() as tmp:
            a, b = [Path(tmp) / n for n in ("a.3mf", "b.3mf")]
            for path, walls in [(a, [4, 4]), (b, [other, target])]:
                xml = "<config>"
                for i, count in enumerate(walls, 1):
                    xml += f'<object id="{i}"><metadata key="wall_loops" value="{count}"/></object>'
                for i in [1, 2]:
                    xml += f'<plate><metadata key="plater_id" value="{i}"/><model_instance><metadata key="object_id" value="{2 if shared else i}"/></model_instance></plate>'
                with zipfile.ZipFile(path, "w") as archive:
                    if absent:
                        xml = xml.replace('object id="1"', 'object id="3"')
                    archive.writestr("Metadata/model_settings.config", xml + "</config>")
                    archive.writestr("3D/Objects/part.model", b"new" if mesh and path == b else b"old")
            return subprocess.run([sys.executable, SCRIPT, a, b, "2"], capture_output=True, text=True)

    def test_isolated(self):
        result = self.compare()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("4 -> 6", result.stdout)

    def test_other_plate(self):
        self.assertIn("Other data changed", self.compare(other=7).stderr)

    def test_shared(self):
        self.assertIn("shared plate objects", self.compare(shared=True).stderr)

    def test_unchanged(self):
        self.assertIn("No supported change", self.compare(target=4).stderr)

    def test_geometry_also_changed(self):
        self.assertIn("Other data changed", self.compare(mesh=True).stderr)

    def test_missing_object(self):
        self.assertIn("missing object", self.compare(absent=True).stderr)
