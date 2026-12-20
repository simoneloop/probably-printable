import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/probably-printable/scripts"))
from check_paths import probe

START = """G21
G90
M83
; CHANGE_LAYER
; Z_HEIGHT: 0.2
G1 X0 Y5 Z.2
; FEATURE: Outer wall
"""


def check(moves, axis="X"):
    return probe((START + moves).splitlines(), axis, (4, 6), (2, 8))[0]


class PathTest(unittest.TestCase):
    def test_root_passes_but_modifier_boundary_fails(self):
        same = START + "G1 X20 E1"
        split = START + "G1 X15 E1\nG1 E-.8\nG1 X15.2\nG1 X20 E1"
        for text, expected in [(same, 1), (split, 0)]:
            root = probe(text.splitlines(), "X", (4, 6), (2, 8))[0]
            boundary = probe(text.splitlines(), "X", (14, 16), (2, 8))[0]
            self.assertEqual(root.outer, 1)
            self.assertEqual(boundary.outer, expected)

    def test_inner_only_is_distinct(self):
        layer = check("; FEATURE: Inner wall\nG1 X10 E1")
        self.assertEqual((layer.outer, layer.inner), (0, 1))

    def test_through(self):
        self.assertEqual(check("G1 X10 E.2").outer, 1)
        self.assertEqual(check("G1 X5 E1\nG1 F900\nG1 X10 E1\nG1 X0 E1").outer, 2)
        self.assertEqual(check("G1 Y0 X5\nG1 Y10 E1", "Y").outer, 1)
        self.assertEqual(check("; FEATURE: Inner wall\nG1 X7 E1").inner, 1)

    def test_discontinuities(self):
        for gap in ["G1 X5.1", "G0 X5.1", "G1 E-.8", "; FEATURE: Inner wall",
                    "G1 Y12 E1", "G1 Z.4\nG1 Z.2", "G3 X5.1 I.05 J0 E1"]:
            with self.subTest(gap=gap):
                layer = check(f"G1 X5 E1\n{gap}\nG1 X9 Y5 E1")
                self.assertEqual(layer.inner + layer.outer, 0)

    def test_nonwalls(self):
        for feat in ("Sparse infill", "Support", "Bridge", "Custom"):
            self.assertEqual(check(f"; FEATURE: {feat}\nG1 X10 E1").outer, 0)

    def test_lateral_clipping(self):
        self.assertEqual(check("G1 X10 Y15 E1").outer, 0)
        self.assertEqual(check("G1 X0 Y0\nG1 X10 Y10 E1").outer, 1)
        self.assertEqual(check("G1 X6 E1").outer, 0)

    def test_resume_wall_after_wipe(self):
        moves = "; WIPE_START\nG1 X10 E-.8\n; WIPE_END\nG1 X0\nG1 E.8\nG1 X10 E1"
        self.assertEqual(check(moves).outer, 1)

    def test_arc(self):
        s = check("G2 X10 I5 J0 E1")
        self.assertEqual((s.outer, s.skipped), (0, 1))

    def test_modes(self):
        for text in ["M82", "G91", "G20", "G1 X5E.8", "; CHANGE_LAYER",
                     "; layer num/total_layer_count: 1/2"]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                check(text)
        with self.assertRaises(ValueError):
            probe(["G1 X11 E1"], "X", (4, 6), (2, 8))

    def test_layers(self):
        lines = START + """G1 X5 E1
; CHANGE_LAYER
; Z_HEIGHT: 0.4
G1 Z.4
; FEATURE: Outer wall
G1 X10 E1
"""
        self.assertEqual([s.outer for s in probe(lines.splitlines(), "X", (4, 6), (2, 8))], [0, 0])
