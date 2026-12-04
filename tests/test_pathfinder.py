"""Run: python3 -m unittest tests.test_pathfinder  (or make test)"""

import math
import unittest
from grid_graph import GridGraph
from pathfinder import astar, dijkstra, build_threat_field, reconstruct_path


class TestAStar(unittest.TestCase):

    def test_straight_line_no_threat(self):
        """20x10 grid, no threat: (0,5)->(10,5) costs 10.0 and the path has 11 cells."""
        self.skipTest("TODO")

    def test_diagonal_cost(self):
        """No threat: (0,0)->(5,5) costs 5*sqrt(2)."""
        self.skipTest("TODO")

    def test_start_equals_goal(self):
        """Path == [start], cost == 0."""
        self.skipTest("TODO")

    def test_goal_on_boundary(self):
        """Goal at a corner (19, 9) is found."""
        self.skipTest("TODO")

    def test_out_of_bounds_raises(self):
        """An out-of-bounds start or goal raises ValueError."""
        self.skipTest("TODO")

    def test_path_is_connected(self):
        """Each consecutive pair of cells in the path differs by at most 1 in x and in y."""
        self.skipTest("TODO")

    def test_avoids_high_threat(self):
        """A defender right on the straight line: the path goes AROUND it (never enters the defender cell)."""
        self.skipTest("TODO")

    def test_turn_penalty_prefers_straighter_path(self):
        """With a big turn_penalty, the result has fewer 90+ degree turns than with turn_penalty 0."""
        self.skipTest("TODO")

class TestOptimality(unittest.TestCase):

    def test_astar_matches_dijkstra_cost(self):
        """Random threat fields (fixed seed): astar.cost == dijkstra.cost every time."""
        self.skipTest("TODO")

    def test_astar_expands_fewer_nodes(self):
        """On an open field, astar.expanded < dijkstra.expanded."""
        self.skipTest("TODO")

    def test_matches_networkx(self):
        """turn_penalty=0: dijkstra cost == nx.path_weight(G, nx.dijkstra_path(G, s, t)) using graph.to_networkx()."""
        self.skipTest("TODO")

class TestReconstructPath(unittest.TestCase):

    def test_reconstruct_simple_chain(self):
        """prev={(0,0,None): None, (1,0,0): (0,0,None), (2,0,0): (1,0,0)} gives [(0,0), (1,0), (2,0)]."""
        self.skipTest("TODO")


if __name__ == '__main__':
    unittest.main()
