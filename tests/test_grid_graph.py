"""Run: python3 -m unittest tests.test_grid_graph  (or make test)"""

import math
import unittest
from grid_graph import GridGraph, DIRECTIONS

E, NE, N, W, SE = 0, 1, 2, 4, 7   # direction indexes, to make the tests readable


class TestGridGraph(unittest.TestCase):

    def setUp(self):
        # Runs before EVERY test, so each test gets a fresh 100x50 field.
        self.g = GridGraph(100, 50)

    def count(self, cell):
        """How many neighbors a cell has (neighbors is a generator, so count by looping)."""
        return sum(1 for _ in self.g.neighbors(cell))

    def test_len(self):
        """GridGraph(100, 50) has 5000 nodes."""
        self.assertEqual(len(self.g), 5000)

    def test_in_bounds(self):
        """(0,0) and (99,49) are in; (-1,0), (100,0), and (0,50) are out."""
        self.assertTrue(self.g.in_bounds((0, 0)))
        self.assertTrue(self.g.in_bounds((99, 49)))
        for cell in [(-1, 0), (100, 0), (0, 50)]:
            self.assertFalse(self.g.in_bounds(cell), cell)

    def test_interior_has_8_neighbors(self):
        """Cell (10, 10) has 8 neighbors."""
        self.assertEqual(self.count((10, 10)), 8)

    def test_edge_has_5_neighbors(self):
        """Cell (0, 10) and cell (10, 49) each have 5."""
        self.assertEqual(self.count((0, 10)), 5)
        self.assertEqual(self.count((10, 49)), 5)

    def test_corner_has_3_neighbors(self):
        """All four corners have exactly 3."""
        for corner in [(0, 0), (99, 0), (0, 49), (99, 49)]:
            self.assertEqual(self.count(corner), 3, corner)

    def test_neighbors_all_in_bounds(self):
        """No cell in a small 5x4 grid yields an out-of-bounds neighbor."""
        small = GridGraph(5, 4)
        for x in range(5):
            for y in range(4):
                for nbr, d in small.neighbors((x, y)):
                    self.assertTrue(small.in_bounds(nbr), (x, y, nbr))
                    # Also check the direction index really matches the move.
                    self.assertEqual((nbr[0] - x, nbr[1] - y), DIRECTIONS[d])

    def test_move_costs(self):
        """Orthogonal directions cost 1.0; diagonals cost math.sqrt(2) (assertAlmostEqual)."""
        for d in range(8):
            expected = 1.0 if d % 2 == 0 else math.sqrt(2)
            self.assertAlmostEqual(GridGraph.move_cost(d), expected)

    def test_turn_angle(self):
        """None->any = 0, E->E = 0, E->NE = 45, E->N = 90, E->W = 180, E->SE = 45 (wraps around)."""
        ta = GridGraph.turn_angle
        self.assertEqual(ta(None, N), 0)
        self.assertEqual(ta(E, E), 0)
        self.assertEqual(ta(E, NE), 45)
        self.assertEqual(ta(E, N), 90)
        self.assertEqual(ta(E, W), 180)
        self.assertEqual(ta(E, SE), 45)    # 0 -> 7 is one step the short way, not 7 steps

    def test_threat_added_to_step_cost(self):
        """threat={(1,0): 5.0}: stepping E from (0,0) costs 6.0."""
        g = GridGraph(10, 10, threat={(1, 0): 5.0})
        self.assertAlmostEqual(g.step_cost((0, 0), None, E), 6.0)
        # Threat is on the cell you ENTER, so stepping OUT of (1,0) doesn't pay it.
        self.assertAlmostEqual(g.step_cost((1, 0), E, E), 1.0)

    def test_turn_penalty_applied(self):
        """turn_penalty=3: E then N (90 deg) adds 3; E then NE (45 deg) adds 0."""
        g = GridGraph(10, 10, turn_penalty=3)
        self.assertAlmostEqual(g.step_cost((5, 5), E, N), 1.0 + 3)
        self.assertAlmostEqual(g.step_cost((5, 5), E, NE), math.sqrt(2))

    def test_to_networkx_matches(self):
        """The networkx graph has the same nodes, and an edge's weight equals step_cost with no turn."""
        g = GridGraph(6, 4, threat={(2, 1): 4.0})
        G = g.to_networkx()
        self.assertEqual(G.number_of_nodes(), len(g))
        self.assertAlmostEqual(G[(1, 1)][(2, 1)]["weight"], g.step_cost((1, 1), None, E))


if __name__ == '__main__':
    unittest.main()
