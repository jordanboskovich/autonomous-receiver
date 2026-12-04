"""Run: python3 -m unittest tests.test_grid_graph  (or make test)"""

import math
import unittest
from grid_graph import GridGraph, DIRECTIONS


class TestGridGraph(unittest.TestCase):

    def test_len(self):
        """GridGraph(100, 50) has 5000 nodes."""
        self.skipTest("TODO")

    def test_in_bounds(self):
        """(0,0) and (99,49) are in; (-1,0), (100,0), and (0,50) are out."""
        self.skipTest("TODO")

    def test_interior_has_8_neighbors(self):
        """Cell (10, 10) has 8 neighbors."""
        self.skipTest("TODO")

    def test_edge_has_5_neighbors(self):
        """Cell (0, 10) and cell (10, 49) each have 5."""
        self.skipTest("TODO")

    def test_corner_has_3_neighbors(self):
        """All four corners have exactly 3."""
        self.skipTest("TODO")

    def test_neighbors_all_in_bounds(self):
        """No cell in a small 5x4 grid yields an out-of-bounds neighbor."""
        self.skipTest("TODO")

    def test_move_costs(self):
        """Orthogonal directions cost 1.0; diagonals cost math.sqrt(2) (assertAlmostEqual)."""
        self.skipTest("TODO")

    def test_turn_angle(self):
        """None->any = 0, E->E = 0, E->NE = 45, E->N = 90, E->W = 180, E->SE = 45 (wraps around)."""
        self.skipTest("TODO")

    def test_threat_added_to_step_cost(self):
        """threat={(1,0): 5.0}: stepping E from (0,0) costs 6.0."""
        self.skipTest("TODO")

    def test_turn_penalty_applied(self):
        """turn_penalty=3: E then N (90 deg) adds 3; E then NE (45 deg) adds 0."""
        self.skipTest("TODO")


if __name__ == '__main__':
    unittest.main()
