import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

SCRIPT = Path(__file__).resolve().parents[1] / "skills/probably-printable/scripts/check_slice.py"


class SliceTest(unittest.TestCase):
    def check(self, code, message, *, warning="", xml="", plate=2, rc=0, expected=2):
        with tempfile.TemporaryDirectory() as work:
            folder = Path(work)
            data = {"return_code": rc, "sliced_plates": [{"id": 2, "warning_message": warning}]}
            (folder / "result.json").write_text(json.dumps(data), encoding="utf-8")
            with zipfile.ZipFile(folder / "test.3mf", "w") as archive:
                if xml is not None:
                    archive.writestr("Metadata/slice_info.config", f"""
                        <config><plate><metadata key="index" value="{plate}"/>
                        <metadata key="support_used" value="false"/>{xml}
                        </plate></config>""")
            result = subprocess.run([sys.executable, SCRIPT, "result.json", "test.3mf",
                                     "--plates", str(expected)], cwd=work, text=True, capture_output=True)
            self.assertEqual(result.returncode, code, result.stdout + result.stderr)
            self.assertIn(message, result.stdout)

    def test_invalid_return_type(self):
        self.check(2, "CLI return_code=False", rc=False)

    def test_duplicate_flags(self):
        self.check(2, "Duplicate metadata", xml='<metadata key="index" value="2"/>')
        self.check(2, "Duplicate metadata", xml='<metadata key="outside" value="true"/>'
                   '<metadata key="outside" value="false"/>')

    def test_nonfirst_plate(self):
        self.check(0, "Plate 2: support_used=false")

    def test_hidden_warning(self):
        self.check(1, "XML plate 2: bed_temperature_too_high_than_filament level=3 code=1000C001",
                   xml='<warning msg="bed_temperature_too_high_than_filament" level="3" error_code="1000C001"/>')

    def test_json_only_warning(self):
        self.check(1, "JSON plate 2: check overhang", warning="check overhang")

    def test_failed_export(self):
        self.check(2, "CLI return_code=-13", rc=-13)

    def test_missing_metadata(self):
        self.check(2, "slice_info.config", xml=None)

    def test_json_on_missing_metadata(self):
        self.check(2, "CLI return_code=-13", rc=-13, xml=None)

    def test_skipped(self):
        self.check(2, "skipped object pin", xml='<object name="pin" skipped="true"/>')

    def test_mismatch(self):
        self.check(2, "Plate mismatch", plate=1)
        self.check(2, "Plate mismatch", expected=1)

    def test_outside(self):
        self.check(2, "outside", xml='<metadata key="outside" value="true"/>')

    def test_malformed_xml(self):
        self.check(2, "incomplete", xml="<warning")

    def test_errors_take_precedence(self):
        self.check(2, "XML plate 2: invalid", xml='<error msg="invalid"/>', warning="check overhang")
