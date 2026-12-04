"""Run: python3 -m unittest tests.test_threat_field  (or make test)"""

import math
import unittest
from grid_graph import GridGraph
from pathfinder import build_threat_field


class TestMultiSourceBFS(unittest.TestCase):

    def test_defender_cell_has_max_threat(self):
        """One defender at (50,25): threat[(50,25)] == max_penalty."""
        self.skipTest("TODO")

    def test_threat_decays_outward(self):
        """Threat strictly decreases at steps 0, 1, 2, ..., radius away."""
        self.skipTest("TODO")

    def test_no_threat_beyond_radius(self):
        """A cell radius+1 steps away is absent from the dict (or 0)."""
        self.skipTest("TODO")

    def test_multiple_sources_at_once(self):
        """Two far-apart defenders both get max threat at their own cells."""
        self.skipTest("TODO")

    def test_overlap_uses_nearest(self):
        """Two defenders 4 apart: the midpoint threat equals the single-defender value at distance 2 (max, not sum)."""
        self.skipTest("TODO")

    def test_defender_at_edge(self):
        """Defender at (0,0): no out-of-bounds keys and no crash."""
        self.skipTest("TODO")

    def test_no_defenders(self):
        """An empty defender list gives an empty threat dict."""
        self.skipTest("TODO")


if __name__ == '__main__':
    unittest.main()
