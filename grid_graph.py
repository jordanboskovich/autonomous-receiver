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
        # TODO: store all four; default threat to {} if None
        raise NotImplementedError

    def in_bounds(self, cell: tuple[int, int]) -> bool:
        """True if 0 <= x < width and 0 <= y < height.  O(1)."""
        # TODO
        raise NotImplementedError

    def neighbors(self, cell: tuple[int, int]):
        """Yield (neighbor_cell, direction_index) for every in-bounds 8-neighbor.

        - Interior cell -> 8 neighbors, edge -> 5, corner -> 3.
        - Loop over enumerate(DIRECTIONS), build (x + dx, y + dy), and keep it
          only if in_bounds.
        - This is the grid version of HW10A's graph[node] adjacency lookup.
        """
        # TODO
        raise NotImplementedError

    @staticmethod
    def move_cost(direction: int) -> float:
        """Base distance of one step: 1 for orthogonal, sqrt(2) for diagonal.

        Hint: in DIRECTIONS, the even indices are orthogonal and the odd ones diagonal.
        """
        # TODO
        raise NotImplementedError

    @staticmethod
    def turn_angle(prev_dir, new_dir: int) -> int:
        """Turn size in degrees (0, 45, 90, 135, 180) going from prev_dir to new_dir.

        - prev_dir None (the start, with no heading yet) -> 0.
        - diff = abs(new_dir - prev_dir) % 8; steps = min(diff, 8 - diff);
          return steps * 45
        """
        # TODO
        raise NotImplementedError

    def step_cost(self, cell, prev_dir, new_dir: int) -> float:
        """Total cost of stepping from `cell` in direction new_dir.

            move_cost(new_dir)
          + threat.get(next_cell, 0.0)          # threat of the cell being ENTERED
          + turn_penalty if turn_angle(prev_dir, new_dir) >= 90 else 0

        Every term is >= 0, which Dijkstra and A* both require.

        ORAL EXAM: because the cost depends on prev_dir, the search state has to
        be (x, y, heading), not just (x, y). See pathfinder.py.
        """
        # TODO
        raise NotImplementedError

    def to_networkx(self):
        """Build an equivalent networkx.DiGraph for the correctness and speed comparison.

        - One node per cell; one edge u->v per neighbor, with
          weight = move_cost + threat of v.
        - networkx has no notion of heading, so this ignores turn_penalty.
          Compare against your Dijkstra only with turn_penalty = 0.
        """
        # TODO: import networkx as nx; G = nx.DiGraph(); G.add_edge(u, v, weight=w)
        raise NotImplementedError

    def __len__(self) -> int:
        """Number of nodes (cells)."""
        # TODO
        raise NotImplementedError
