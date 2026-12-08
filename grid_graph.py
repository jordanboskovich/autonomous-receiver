"""
grid_graph.py - the football field as an implicit 2D grid graph.

Bootstrap extension of HW10A/B: instead of storing an adjacency list
(dict[int, list[int]]), neighbors are COMPUTED on demand from (x, y).
A 100 x 50 field has 5,000 nodes and roughly 8 * 5,000 = 40,000 directed edges,
so an explicit adjacency dict would just be a waste of memory.

Coordinates:  x in [0, width)   (downfield, 100 ft)
              y in [0, height)  (sideline to sideline, 50 ft)
Cells are 1 ft x 1 ft, so the node is the cell (x, y), with x and y as ints.
"""

import math
import networkx as nx

# The 8 move directions. A direction's INDEX (0-7) doubles as its "heading",
# which the turn penalty uses. Neighbors in this list are 45 degrees apart.
DIRECTIONS = [
    (1, 0),    # 0: E  (downfield)
    (1, 1),    # 1: NE
    (0, 1),    # 2: N
    (-1, 1),   # 3: NW
    (-1, 0),   # 4: W
    (-1, -1),  # 5: SW
    (0, -1),   # 6: S
    (1, -1),   # 7: SE
]

SQRT2 = math.sqrt(2)


class GridGraph:
    def __init__(self, width: int = 100, height: int = 50,
                 threat=None, turn_penalty: float = 0.0):
        """
        width, height  grid size in cells
        threat         dict[(x, y)] -> float extra cost to ENTER that cell,
                       usually built by pathfinder.build_threat_field().
                       None means no threat (an empty dict).
        turn_penalty   flat extra cost for any turn of 90 degrees or more.
                       0 turns the feature off.
        """
        self.width = width
        self.height = height
        if threat is None:
            self.threat = [[0 for w in width] for h in height]
        else:
            self.threat = threat
        self.turn_penalty = turn_penalty

    def in_bounds(self, cell: tuple[int, int]) -> bool:
        """True if 0 <= x < width and 0 <= y < height.  O(1)."""
        if 0 <= cell[0] < self.width and 0 <= cell[1] < self.height:
            return True
        else: 
            return False

    def neighbors(self, cell: tuple[int, int]):
        """Yield (neighbor_cell, direction_index) for every in-bounds 8-neighbor.
        Interior cell -> 8 neighbors, edge -> 5, corner -> 3."""
        x = cell[0]
        y = cell[1]
        for index, direction in enumerate(DIRECTIONS):
            if self.in_bounds((x+direction[0], y+direction[1])):
                yield ((direction[0]+x, direction[1]+y),index)

    @staticmethod
    def move_cost(direction: int) -> float:
        """Base distance of one step: 1 for orthogonal, sqrt(2) for diagonal."""
        if direction%2 == 0:
            return 1
        else: 
            return SQRT2

    @staticmethod
    def turn_angle(prev_dir, new_dir: int) -> int:
        """Turn size in degrees (0, 45, 90, 135, 180) going from prev_dir to new_dir."""
        if prev_dir is None:
            return 0
        diff = abs(new_dir - prev_dir)%8
        steps = min(diff, 8-diff)
        return steps*45

    def step_cost(self, cell, prev_dir, new_dir: int) -> float:
        """Total cost of stepping from `cell` in direction new_dir.
        Every term is >= 0, which Dijkstra and A* both require."""
        dx, dy = DIRECTIONS[new_dir]
        next_cell = (cell[0]+dx, cell[1]+dy)

        if self.turn_angle(prev_dir, new_dir) >= 90:
            return self.move_cost(new_dir) + self.threat.get(next_cell, 0.0) + self.turn_penalty

        return self.move_cost(new_dir) + self.threat.get(next_cell, 0.0)

    def to_networkx(self):
        """Build an equivalent networkx.DiGraph for the correctness and speed comparison.

        - One node per cell; one edge u->v per neighbor, with
          weight = move_cost + threat of v.
        - networkx has no notion of heading, so this ignores turn_penalty.
          Compare against your Dijkstra only with turn_penalty = 0.
        """
        G = nx.DiGraph()

        for x in range(self.width):
            for y in range(self.height):
                u = (x, y)
                for v, d in self.neighbors(u):
                    w = self.move_cost(d) + self.threat.get(v, 0.0)
                    G.add_edge(u, v, w)

    def __len__(self) -> int:
        """Number of nodes (cells)."""
        return self.width*self.height
