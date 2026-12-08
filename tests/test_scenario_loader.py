"""Run: python3 -m unittest tests.test_scenario_loader  (or make test)"""

import json
import math
import os
import tempfile
import unittest
from scenario_loader import load_scenario, load_defenders_csv

# Build paths from this file's location, so the tests work from any directory.
SCENARIOS = os.path.join(os.path.dirname(__file__), "..", "scenarios")


def scenario_path(name):
    return os.path.join(SCENARIOS, name)


class TestScenarioLoader(unittest.TestCase):

    def test_loads_all_three_routes(self):
        """slant, post, and fade.json each load with 7 defenders and a receiver."""
        for name in ("slant", "post", "fade"):
            s = load_scenario(scenario_path(f"{name}.json"))
            self.assertEqual(s.name, name)
            self.assertEqual(len(s.defenders), 7)
            self.assertEqual(s.receiver.role, "receiver")
            self.assertTrue(all(d.role == "defender" for d in s.defenders))

    def test_target_is_tuple_of_ints(self):
        """scenario.target is an (int, int) tuple."""
        s = load_scenario(scenario_path("slant.json"))
        self.assertIsInstance(s.target, tuple)
        self.assertEqual(len(s.target), 2)
        self.assertTrue(all(isinstance(v, int) for v in s.target))
        self.assertEqual(s.target, (24, 22))

    def test_defender_cells(self):
        """defender_cells() returns 7 in-bounds (x, y) tuples."""
        s = load_scenario(scenario_path("slant.json"))
        cells = s.defender_cells()
        self.assertEqual(len(cells), 7)
        for x, y in cells:
            self.assertIsInstance(x, int)
            self.assertTrue(0 <= x < s.length and 0 <= y < s.width)

    def test_csv_loader(self):
        """cover2_defenders.csv gives 7 Bots with role "defender"."""
        bots = load_defenders_csv(scenario_path("cover2_defenders.csv"))
        self.assertEqual(len(bots), 7)
        self.assertTrue(all(b.role == "defender" for b in bots))
        self.assertEqual(bots[0].bot_id, "CB1")
        self.assertEqual(bots[0].cell(), (14, 9))

    def test_out_of_bounds_raises(self):
        """Write a temp JSON with a defender at x=150; load_scenario raises ValueError. (Use the tempfile module.)"""
        with open(scenario_path("slant.json")) as f:
            data = json.load(f)
        data["defenders"][0]["x"] = 150
        # delete=False so we can reopen it by name (needed on some OSes), then clean up ourselves.
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as tmp:
            json.dump(data, tmp)
        try:
            with self.assertRaises(ValueError):
                load_scenario(tmp.name)
        finally:
            os.remove(tmp.name)


if __name__ == '__main__':
    unittest.main()
