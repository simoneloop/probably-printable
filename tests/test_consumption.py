import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/probably-printable/scripts/check_consumption.py"


def gcode(weight="36.00", length="12000", walls=2, pattern="grid"):
    return f"""; HEADER_BLOCK_START
; BambuStudio 02.07.01.62
; total filament length [mm] : {length}
; total filament weight [g] : {weight}
; HEADER_BLOCK_END
; CONFIG_BLOCK_START
; layer_height = 0.2
; sparse_infill_pattern = {pattern}
; sparse_infill_density = 30%
; wall_loops = {walls}
; CONFIG_BLOCK_END
"""


class ConsumptionTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.ref = self.folder / "preview.gcode"
        self.ref.write_text(gcode(), encoding="utf-8-sig")
        self.test = self.folder / "cli.gcode"

    def compare(self, code, *args):
        result = subprocess.run([sys.executable, "-B", SCRIPT, self.ref, self.test, *args],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def test_same_density_different_walls_and_pattern(self):
        self.test.write_text(gcode("15.00", "5000", 1, "lightning"))
        output = self.compare(1)
        self.assertIn("-21.00 g / -7 m", output)
        self.assertIn("wall_loops 2 -> 1", output)
        self.assertIn("sparse_infill_pattern grid -> lightning", output)
        self.assertNotIn("sparse_infill_density", output)

    def test_different_totals_with_same_global_settings(self):
        self.test.write_text(gcode("36.04", "12014"))
        output = self.compare(1)
        self.assertIn("+0.04 g / +0.014 m", output)
        self.assertIn("overrides", output)

    def test_settings_change_even_when_totals_match(self):
        self.test.write_text(gcode(walls=3))
        self.assertIn("wall_loops 2 -> 3", self.compare(1))

    def test_only_selected_plate(self):
        self.test = self.folder / "test.gcode.3mf"
        with zipfile.ZipFile(self.test, "w") as archive:
            archive.writestr("Metadata/plate_1.gcode", gcode(walls=3))
            archive.writestr("Metadata/plate_2.gcode", gcode())
        self.compare(0, "--plate", "2")
        self.compare(1, "--plate", "1")
        self.compare(2, "--plate", "3")
        self.compare(2)

    def test_unsliced_project(self):
        self.test = self.folder / "design.3mf"
        with zipfile.ZipFile(self.test, "w") as archive:
            archive.writestr("Metadata/project_settings.config", "{}")
        self.assertIn("sliced 3MF", self.compare(2, "--plate", "1"))

    def test_sums_materials_without_counting_a_total_twice(self):
        self.test.write_text(gcode("20.50, 15.50", "7000, 5000"))
        self.assertIn("Test 36.00 g / 12 m", self.compare(0))

    def test_incomplete_or_ambiguous_header(self):
        for data in (gcode(weight="NaN"), gcode(weight="36, 1"),
                     gcode().split("; CONFIG_BLOCK_END")[0],
                     gcode().replace("; wall_loops = 2", ""),
                     gcode().replace("; wall_loops = 2", "; wall_loops = 2\n; wall_loops = 1")):
            with self.subTest(data=data):
                self.test.write_text(data)
                self.compare(2)
