"""Run: python3 -m unittest tests.test_scenario_loader  (or make test)"""

import math
import unittest
import os
from scenario_loader import load_scenario, load_defenders_csv


class TestScenarioLoader(unittest.TestCase):

    def test_loads_all_three_routes(self):
        """slant, post, and fade.json each load with 7 defenders and a receiver."""
        self.skipTest("TODO")

    def test_target_is_tuple_of_ints(self):
        """scenario.target is an (int, int) tuple."""
        self.skipTest("TODO")

    def test_defender_cells(self):
        """defender_cells() returns 7 in-bounds (x, y) tuples."""
        self.skipTest("TODO")

    def test_csv_loader(self):
        """cover2_defenders.csv gives 7 Bots with role "defender"."""
        self.skipTest("TODO")

    def test_out_of_bounds_raises(self):
        """Write a temp JSON with a defender at x=150; load_scenario raises ValueError. (Use the tempfile module.)"""
        self.skipTest("TODO")


if __name__ == '__main__':
    unittest.main()
