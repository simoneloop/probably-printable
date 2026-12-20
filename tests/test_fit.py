import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"skills/probably-printable/scripts"))
from check_fit import fit


class Fits(unittest.TestCase):
    def test_scale_can_lose_retention(self):
        self.assertTrue(fit(10.4, 10, maximum=.25)["within_given_limits"])
        scaled = fit(10.4, 10, scale=1.5, maximum=.25)
        self.assertAlmostEqual(scaled["centered_side_mm"], .30)
        self.assertFalse(scaled["within_given_limits"])
        self.assertAlmostEqual(fit(15.4, 15)["total_mm"], .4)

    def test_offset_causes_collision(self):
        r = fit(10.4, 10, .1, .1, shift=.15, minimum=0)
        self.assertAlmostEqual(r["min_side_mm"], -.05)
        self.assertTrue(r["interference_possible"])
        self.assertFalse(r["within_given_limits"])

    def test_nominal_is_not_validation(self):
        self.assertIsNone(fit(10, 10)["within_given_limits"])

    def test_invalid_inputs(self):
        for args in [dict(scale=0), dict(shift=-1), dict(insert_error=float("nan")),
                     dict(minimum=1, maximum=0), dict(socket_error=11)]:
            with self.assertRaises(ValueError):
                fit(10, 9, **args)

    def test_rotation_at_max_shift(self):
        for socket, original, revised in [(10.4, 9.6, 9.4), (13, 12, 11.8)]:
            with self.subTest(socket=socket):
                self.assertFalse(fit(socket, original, shift=.3)["interference_possible"])
                for angle in (2, -2, 92):
                    self.assertTrue(fit(socket, original, shift=.3, square_angle=angle)["interference_possible"])
                    self.assertFalse(fit(socket, revised, shift=.3, square_angle=angle)["interference_possible"])

    def test_rotated_square_size_error(self):
        r = fit(15, 10, insert_error=.2, square_angle=45)
        self.assertAlmostEqual(r["min_side_mm"], (15-10.2*2**.5)/2)
