"""Run: python3 -m unittest tests.test_pathfinder  (or make test)"""

import math
import random
import unittest

import networkx as nx

from grid_graph import GridGraph
from pathfinder import astar, dijkstra, build_threat_field, reconstruct_path


def count_sharp_turns(path):
    """Number of 90+ degree direction changes along a path of (x, y) cells."""
    moves = [(b[0] - a[0], b[1] - a[1]) for a, b in zip(path, path[1:])]
    turns = 0
    for (dx1, dy1), (dx2, dy2) in zip(moves, moves[1:]):
        # Dot product <= 0 means the angle between the two moves is >= 90 degrees.
        if dx1 * dx2 + dy1 * dy2 <= 0:
            turns += 1
    return turns


class TestAStar(unittest.TestCase):

    def setUp(self):
        self.g = GridGraph(20, 10)

    def test_straight_line_no_threat(self):
        """20x10 grid, no threat: (0,5)->(10,5) costs 10.0 and the path has 11 cells."""
        r = astar(self.g, (0, 5), (10, 5))
        self.assertAlmostEqual(r.cost, 10.0)
        self.assertEqual(len(r.path), 11)
        self.assertEqual(r.path[0], (0, 5))
        self.assertEqual(r.path[-1], (10, 5))

    def test_diagonal_cost(self):
        """No threat: (0,0)->(5,5) costs 5*sqrt(2)."""
        self.assertAlmostEqual(astar(self.g, (0, 0), (5, 5)).cost, 5 * math.sqrt(2))

    def test_start_equals_goal(self):
        """Path == [start], cost == 0."""
        r = astar(self.g, (3, 3), (3, 3))
        self.assertEqual(r.path, [(3, 3)])
        self.assertEqual(r.cost, 0)

    def test_goal_on_boundary(self):
        """Goal at a corner (19, 9) is found."""
        r = astar(self.g, (0, 0), (19, 9))
        self.assertEqual(r.path[-1], (19, 9))
        self.assertLess(r.cost, math.inf)

    def test_out_of_bounds_raises(self):
        """An out-of-bounds start or goal raises ValueError."""
        with self.assertRaises(ValueError):
            astar(self.g, (-1, 0), (5, 5))
        with self.assertRaises(ValueError):
            astar(self.g, (0, 0), (20, 5))

    def test_path_is_connected(self):
        """Each consecutive pair of cells in the path differs by at most 1 in x and in y."""
        g = GridGraph(30, 20)
        g.threat = build_threat_field(g, [(10, 10), (15, 5), (20, 14)])
        path = astar(g, (0, 10), (29, 10)).path
        for a, b in zip(path, path[1:]):
            self.assertLessEqual(abs(a[0] - b[0]), 1)
            self.assertLessEqual(abs(a[1] - b[1]), 1)
            self.assertNotEqual(a, b)

    def test_avoids_high_threat(self):
        """A defender right on the straight line: the path goes AROUND it (never enters the defender cell)."""
        g = GridGraph(30, 20)
        g.threat = build_threat_field(g, [(15, 10)], radius=3, max_penalty=50.0)
        path = astar(g, (0, 10), (29, 10)).path
        self.assertNotIn((15, 10), path)

    def test_turn_penalty_prefers_straighter_path(self):
        """With a big turn_penalty, the result has fewer 90+ degree turns than with turn_penalty 0."""
        defenders = [(8, 4), (12, 12), (16, 5), (20, 13)]   # a zig-zag "slalom"
        loose = GridGraph(30, 18)
        loose.threat = build_threat_field(loose, defenders, radius=3)
        strict = GridGraph(30, 18, threat=loose.threat, turn_penalty=20)
        free_path = astar(loose, (0, 9), (29, 9)).path
        stiff_path = astar(strict, (0, 9), (29, 9)).path
        self.assertLessEqual(count_sharp_turns(stiff_path), count_sharp_turns(free_path))
        self.assertEqual(count_sharp_turns(stiff_path), 0)   # 20 per turn: never worth it here


class TestOptimality(unittest.TestCase):

    def test_astar_matches_dijkstra_cost(self):
        """Random threat fields (fixed seed): astar.cost == dijkstra.cost every time."""
        rng = random.Random(42)
        for _ in range(10):
            g = GridGraph(30, 15, turn_penalty=rng.choice([0, 2.0]))
            defenders = [(rng.randrange(30), rng.randrange(15)) for _ in range(5)]
            g.threat = build_threat_field(g, defenders, radius=4)
            s = (rng.randrange(30), rng.randrange(15))
            t = (rng.randrange(30), rng.randrange(15))
            self.assertAlmostEqual(astar(g, s, t).cost, dijkstra(g, s, t).cost)

    def test_astar_expands_fewer_nodes(self):
        """On an open field, astar.expanded < dijkstra.expanded."""
        g = GridGraph(100, 50)
        self.assertLess(astar(g, (0, 25), (99, 25)).expanded,
                        dijkstra(g, (0, 25), (99, 25)).expanded)

    def test_matches_networkx(self):
        """turn_penalty=0: dijkstra cost == nx.path_weight(G, nx.dijkstra_path(G, s, t)) using graph.to_networkx()."""
        g = GridGraph(40, 20, turn_penalty=0)
        g.threat = build_threat_field(g, [(10, 10), (20, 5), (25, 15), (30, 10)])
        G = g.to_networkx()
        s, t = (0, 10), (39, 10)
        nx_cost = nx.path_weight(G, nx.dijkstra_path(G, s, t, weight="weight"), "weight")
        # Compare COSTS, not paths: equal-cost ties may be broken differently.
        self.assertAlmostEqual(dijkstra(g, s, t).cost, nx_cost)


class TestReconstructPath(unittest.TestCase):

    def test_reconstruct_simple_chain(self):
        """prev={(0,0,None): None, (1,0,0): (0,0,None), (2,0,0): (1,0,0)} gives [(0,0), (1,0), (2,0)]."""
        prev = {(0, 0, None): None, (1, 0, 0): (0, 0, None), (2, 0, 0): (1, 0, 0)}
        self.assertEqual(reconstruct_path(prev, (2, 0, 0)), [(0, 0), (1, 0), (2, 0)])


if __name__ == '__main__':
    unittest.main()
