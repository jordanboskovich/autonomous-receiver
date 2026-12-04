"""Run: python3 -m unittest tests.test_bot  (or make test)"""

import math
import unittest
from field import Bot, FieldPosition


class TestBot(unittest.TestCase):

    def test_constructor_sets_fields(self):
        """Bot("CB1", "defender", 3, 4, threat_radius=5) stores the id, role, position, and radius."""
        self.skipTest("TODO")

    def test_invalid_role_raises(self):
        """Bot("X", "lineman", 0, 0) raises ValueError."""
        self.skipTest("TODO")

    def test_update_telemetry(self):
        """update_telemetry(10, 20, 1.57) changes position.x, position.y, and theta."""
        self.skipTest("TODO")

    def test_distance_to_position_and_bot(self):
        """3-4-5 triangle: distance_to works with a FieldPosition AND with another Bot."""
        self.skipTest("TODO")

    def test_threat_max_at_center(self):
        """get_threat_level(own position) == max_penalty."""
        self.skipTest("TODO")

    def test_threat_zero_outside_radius(self):
        """A point at distance >= threat_radius gives 0.0."""
        self.skipTest("TODO")

    def test_threat_decreases_with_distance(self):
        """Threat at d=1 > d=3 > d=5 (radius 6)."""
        self.skipTest("TODO")

    def test_zero_radius_no_crash(self):
        """threat_radius=0 gives 0.0 (no ZeroDivisionError)."""
        self.skipTest("TODO")

    def test_cell(self):
        """Bot at (12.7, 3.2) is in cell (12, 3)."""
        self.skipTest("TODO")


if __name__ == '__main__':
    unittest.main()
