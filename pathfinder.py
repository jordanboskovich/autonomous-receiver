"""
pathfinder.py - threat field (multi-source BFS) plus A* / Dijkstra search.

Pipeline:
    defenders --build_threat_field--> threat dict --GridGraph--> astar / dijkstra --> path

Bootstrap extension of HW10B flights.py: same structure (frontier, visited set,
predecessor "plan" dict, rebuild the path), but it runs on the GridGraph and
uses YOUR MinHeap instead of heapq.
"""

import math
from collections import deque
from itertools import count

from min_heap import MinHeap
from grid_graph import GridGraph


# ---------------------------------------------------------------------------
# 1. Threat field: multi-source BFS  (zyBook Ch. 11 BFS, with many start nodes)
# ---------------------------------------------------------------------------

def build_threat_field(graph: GridGraph, defender_cells, radius: int = 6,
                       max_penalty: float = 10.0) -> dict:
    """Return dict[(x, y)] -> threat for every cell within `radius` steps of ANY defender.

    Algorithm (the same BFS as HW10A, except the queue starts with EVERY defender):
        dist = {}                          # cell -> steps to the NEAREST defender
        queue = deque()
        for c in defender_cells: dist[c] = 0; queue.append(c)
        while queue:
            cell = queue.popleft()
            if dist[cell] == radius: continue          # stop spreading
            for nbr, _ in graph.neighbors(cell):
                if nbr not in dist:                     # dist doubles as the visited set
                    dist[nbr] = dist[cell] + 1
                    queue.append(nbr)
        threat[cell] = max_penalty * (1 - dist[cell] / (radius + 1))

    Why it works: BFS settles cells in order of distance, so the first defender
    to reach a cell is the nearest one. Each cell is visited ONCE in total,
    not once per defender: O(V + E), versus O(D * (V + E)) for D separate BFS runs.

    Notes:
    - Ignore defender cells that are out of bounds; duplicates are fine.
    - Overlapping zones take the NEAREST defender's value (a max, not a sum).
      Be ready to say why: summing would need a BFS per defender.
    - Use (radius + 1) in the falloff so cells at exactly `radius` still get a small threat.
    - Also return nothing for cells beyond radius (absent means 0).
    """
    # TODO
    raise NotImplementedError


# ---------------------------------------------------------------------------
# 2. Heuristic
# ---------------------------------------------------------------------------

def euclidean(a, b) -> float:
    """Straight-line distance between cells a and b.

    Admissible: no path can be shorter than a straight line, and threat and
    turn costs only ADD cost, so h never overestimates.
    (Octile distance is also admissible and tighter, which makes a nice extension benchmark.)
    """
    # TODO: math.dist(a, b)
    raise NotImplementedError


def zero_heuristic(a, b) -> float:
    """h = 0 turns A* into Dijkstra."""
    return 0.0


# ---------------------------------------------------------------------------
# 3. A* / Dijkstra
# ---------------------------------------------------------------------------

class SearchResult:
    """What a search returns: enough for the visualizer and the benchmarks."""

    def __init__(self, path, cost, expanded):
        self.path = path            # list[(x, y)] from start to goal, or [] if unreachable
        self.cost = cost            # float total cost, or math.inf if unreachable
        self.expanded = expanded    # int, number of states popped and expanded (for benchmarks)

    def __repr__(self):
        return f"SearchResult(len={len(self.path)}, cost={self.cost:.2f}, expanded={self.expanded})"


def astar(graph: GridGraph, start, goal, heuristic=euclidean) -> SearchResult:
    """Lowest-cost path from start to goal (both (x, y) cells).

    SEARCH STATE = (x, y, heading), where heading is the direction index used to
    ENTER the cell (None at the start). It has to include heading because
    step_cost depends on the previous direction (the turn penalty).
    The goal test only checks (x, y): reaching goal from any heading counts.

    Outline:
        counter = count()                       # tie-breaker, so states never get compared
        start_state = (sx, sy, None)
        g = {start_state: 0.0}                  # best known cost to each state
        prev = {start_state: None}              # predecessor "plan" dict (HW10B)
        closed = set()                          # O(1) average "already expanded" check
        open_set = MinHeap(); open_set.insert((h(start), next(counter), start_state))

        while open_set:
            f, _, state = open_set.remove()
            if state in closed: continue        # stale duplicate (lazy deletion)
            closed.add(state); expanded += 1
            if (state[0], state[1]) == goal: return SearchResult(reconstruct(...), g[state], expanded)
            for nbr, d in graph.neighbors((x, y)):
                new_state = (nbr[0], nbr[1], d)
                new_g = g[state] + graph.step_cost((x, y), heading, d)
                if new_g < g.get(new_state, inf):
                    g[new_state] = new_g; prev[new_state] = state
                    open_set.insert((new_g + h(nbr, goal), next(counter), new_state))
        return SearchResult([], math.inf, expanded)

    Edge cases: raise ValueError if start or goal is out of bounds; when
    start == goal, return path [start] with cost 0.

    ORAL EXAM: lazy deletion (pushing duplicates and skipping stale pops)
    replaces decrease-key, which a plain binary heap can't do efficiently.
    Complexity: O((V + E) log V); here V = cells * 9 headings.
    """
    # TODO
    raise NotImplementedError


def dijkstra(graph: GridGraph, start, goal) -> SearchResult:
    """Dijkstra is just A* with h = 0. Keep it a one-liner so both share one implementation."""
    # TODO: return astar(graph, start, goal, heuristic=zero_heuristic)
    raise NotImplementedError


def reconstruct_path(prev: dict, end_state) -> list:
    """Walk the predecessor dict back from end_state, then reverse.

    Returns a list of (x, y) cells, dropping heading from each state.
    HW10B used a recursive generator; a while loop plus reverse() is fine and
    can't hit Python's recursion limit on long paths (a 100-step route is close).
    """
    # TODO
    raise NotImplementedError


# ---------------------------------------------------------------------------
# 4. Risk 1 fallback: threat zones that wall off the goal
# ---------------------------------------------------------------------------

def plan_route(graph_width, graph_height, defender_cells, start, goal,
               radius: int = 6, turn_penalty: float = 2.0, min_radius: int = 1):
    """Top-level helper used by main.py.

    Build the threat field, then run astar. Threat only adds cost (it never
    blocks a cell), so a path always exists unless start or goal is invalid.
    EXTENSION: if you later make the defender cells themselves impassable, and
    astar returns no path, shrink `radius` by 1 and retry down to min_radius
    (Risk 1's fallback).

    Returns (SearchResult, threat_dict, graph) so the visualizer can draw everything.
    """
    # TODO
    raise NotImplementedError
