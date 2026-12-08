"""Run: python3 -m unittest tests.test_bot  (or make test)"""

import math
import unittest
from field import Bot, FieldPosition


class TestBot(unittest.TestCase):

    def test_constructor_sets_fields(self):
        """Bot("CB1", "defender", 3, 4, threat_radius=5) stores the id, role, position, and radius."""
        b = Bot("CB1", "defender", 3, 4, threat_radius=5)
        self.assertEqual(b.bot_id, "CB1")
        self.assertEqual(b.role, "defender")
        self.assertEqual((b.position.x, b.position.y), (3.0, 4.0))
        self.assertEqual(b.threat_radius, 5)

    def test_invalid_role_raises(self):
        """Bot("X", "lineman", 0, 0) raises ValueError."""
        with self.assertRaises(ValueError):
            Bot("X", "lineman", 0, 0)

    def test_update_telemetry(self):
        """update_telemetry(10, 20, 1.57) changes position.x, position.y, and theta."""
        b = Bot("WR1", "receiver", 0, 0)
        b.update_telemetry(10, 20, 1.57)
        self.assertEqual((b.position.x, b.position.y, b.theta), (10.0, 20.0, 1.57))

    def test_distance_to_position_and_bot(self):
        """3-4-5 triangle: distance_to works with a FieldPosition AND with another Bot."""
        a = Bot("WR1", "receiver", 0, 0)
        b = Bot("CB1", "defender", 3, 4)
        self.assertAlmostEqual(a.distance_to(FieldPosition(3, 4)), 5.0)
        self.assertAlmostEqual(a.distance_to(b), 5.0)

    def test_threat_max_at_center(self):
        """get_threat_level(own position) == max_penalty."""
        b = Bot("CB1", "defender", 10, 10, threat_radius=6)
        self.assertAlmostEqual(b.get_threat_level(FieldPosition(10, 10), max_penalty=10.0), 10.0)

    def test_threat_zero_outside_radius(self):
        """A point at distance >= threat_radius gives 0.0."""
        b = Bot("CB1", "defender", 10, 10, threat_radius=6)
        self.assertEqual(b.get_threat_level(FieldPosition(16, 10)), 0.0)   # exactly at the radius
        self.assertEqual(b.get_threat_level(FieldPosition(30, 10)), 0.0)   # far away

    def test_threat_decreases_with_distance(self):
        """Threat at d=1 > d=3 > d=5 (radius 6)."""
        b = Bot("CB1", "defender", 10, 10, threat_radius=6)
        t1, t3, t5 = (b.get_threat_level(FieldPosition(10 + d, 10)) for d in (1, 3, 5))
        self.assertGreater(t1, t3)
        self.assertGreater(t3, t5)

    def test_zero_radius_no_crash(self):
        """threat_radius=0 gives 0.0 (no ZeroDivisionError)."""
        b = Bot("CB1", "defender", 10, 10, threat_radius=0)
        self.assertEqual(b.get_threat_level(FieldPosition(10, 10)), 0.0)

    def test_cell(self):
        """Bot at (12.7, 3.2) is in cell (12, 3)."""
        self.assertEqual(Bot("WR1", "receiver", 12.7, 3.2).cell(), (12, 3))


if __name__ == '__main__':
    unittest.main()
