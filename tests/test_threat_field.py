"""Run: python3 -m unittest tests.test_threat_field  (or make test)"""

import math
import unittest
from grid_graph import GridGraph
from pathfinder import build_threat_field

R = 6          # radius used throughout
MAX = 10.0     # max_penalty used throughout


def expected(steps):
    """What the falloff formula gives a cell `steps` away from its nearest defender."""
    return MAX * (1 - steps / (R + 1))


class TestMultiSourceBFS(unittest.TestCase):

    def setUp(self):
        self.g = GridGraph(100, 50)

    def test_defender_cell_has_max_threat(self):
        """One defender at (50,25): threat[(50,25)] == max_penalty."""
        t = build_threat_field(self.g, [(50, 25)], radius=R, max_penalty=MAX)
        self.assertAlmostEqual(t[(50, 25)], MAX)

    def test_threat_decays_outward(self):
        """Threat strictly decreases at steps 0, 1, 2, ..., radius away."""
        t = build_threat_field(self.g, [(50, 25)], radius=R, max_penalty=MAX)
        # Walk straight east: (50 + k, 25) is exactly k BFS steps away.
        values = [t[(50 + k, 25)] for k in range(R + 1)]
        for k in range(R):
            self.assertGreater(values[k], values[k + 1])
        self.assertAlmostEqual(values[R], expected(R))
        self.assertGreater(values[R], 0)     # the (radius + 1) keeps the edge positive

    def test_no_threat_beyond_radius(self):
        """A cell radius+1 steps away is absent from the dict (or 0)."""
        t = build_threat_field(self.g, [(50, 25)], radius=R, max_penalty=MAX)
        self.assertEqual(t.get((50 + R + 1, 25), 0.0), 0.0)
        # With 8-neighbor moves the zone is a square: (2R+1)^2 cells.
        self.assertEqual(len(t), (2 * R + 1) ** 2)

    def test_multiple_sources_at_once(self):
        """Two far-apart defenders both get max threat at their own cells."""
        t = build_threat_field(self.g, [(10, 10), (80, 40)], radius=R, max_penalty=MAX)
        self.assertAlmostEqual(t[(10, 10)], MAX)
        self.assertAlmostEqual(t[(80, 40)], MAX)

    def test_overlap_uses_nearest(self):
        """Two defenders 4 apart: the midpoint threat equals the single-defender value at distance 2 (max, not sum)."""
        t = build_threat_field(self.g, [(48, 25), (52, 25)], radius=R, max_penalty=MAX)
        self.assertAlmostEqual(t[(50, 25)], expected(2))   # a sum would be 2 * expected(2)

    def test_defender_at_edge(self):
        """Defender at (0,0): no out-of-bounds keys and no crash."""
        t = build_threat_field(self.g, [(0, 0)], radius=R, max_penalty=MAX)
        self.assertTrue(all(self.g.in_bounds(c) for c in t))
        self.assertEqual(len(t), (R + 1) ** 2)    # only the in-field quarter of the square

    def test_no_defenders(self):
        """An empty defender list gives an empty threat dict."""
        self.assertEqual(build_threat_field(self.g, []), {})

    def test_out_of_bounds_defender_ignored(self):
        """A defender off the field is skipped instead of crashing."""
        self.assertEqual(build_threat_field(self.g, [(150, 25)]), {})


if __name__ == '__main__':
    unittest.main()
