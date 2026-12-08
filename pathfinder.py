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

    Why it works: BFS settles cells in order of distance, so the first defender
    to reach a cell is the nearest one. Each cell is visited ONCE in total,
    not once per defender: O(V + E), versus O(D * (V + E)) for D separate BFS runs."""
    dist = {} # dist[cell] = # of steps from nearest defender 
    queue = deque() # BFS frontier 

    # instead of starting BFS from one node, put every defender in the queue
    # at distance 0 before the loop, then grow all threat zones outward one ring at a time
    for c in defender_cells:
        # skip out of bounds and duplicates 
        if graph.in_bounds(c) and c not in dist:
            dist[c]=0
            queue.append(c)

    threat = {}
    
    while queue:
        # FIFO: cells come out in order of distance (0, 1, ...)
        cell = queue.popleft()

        # record the cell's threat when it is dequeued 
        threat[cell] = max_penalty * (1-dist[cell]/(radius+1))

        if dist[cell] >= radius:
            continue
        
        # graph.neihbors yields (neighbor_cell, direction_index)
        for nbr, dir in graph.neighbors(cell):

            # first time we see nbr, it was reached by the nearest defender 
            if nbr not in dist: 
                dist[nbr] = dist[cell]+1
                queue.append(nbr)

    return threat
    


# ---------------------------------------------------------------------------
# 2. Heuristic
# ---------------------------------------------------------------------------

def euclidean(a, b) -> float:
    """Straight-line distance between cells a and b.

    Admissible: no path can be shorter than a straight line, and threat and
    turn costs only ADD cost, so h never overestimates.
    """
    return math.dist(a, b)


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

    Lazy deletion (pushing duplicates and skipping stale pops)
    replaces decrease-key, which a plain binary heap can't do efficiently.
    Complexity: O((V + E) log V); here V = cells * 9 headings.
    """
    if not graph.in_bounds(start) or not graph.in_bounds(goal):
        raise ValueError(f"start {start} or goal {goal} is off the field")

    counter = count()
    start_state = (start[0], start[1], None)

    # g[state] = cheapest cost found so far from start to that state
    g = {start_state: 0.0}

    # prev[state] = the state we came from on the best path found so far 
    prev = {start_state: None}

    closed = set()
    expanded = 0

    # the open set / frontier
    open_set = MinHeap()

    # straight-line distance is a good guess because the real remaining cost is never less than the straight-line distance 
    open_set.insert((heuristic(start, goal), next(counter), start_state))

    while open_set:
        _, _, state = open_set.remove() 

        # a state can be in a heap several times, but the first is the cheapest 
        if state in closed:
            continue
        closed.add(state)
        expanded += 1

        x, y, heading = state

        if (x, y) == goal: 
            return SearchResult(reconstruct_path(prev, state), g[state], expanded)

        for nbr, d in graph.neighbors((x, y)):
            new_state = (nbr[0], nbr[1], d)

            if new_state in closed: 
                continue

            new_g = g[state] + graph.step_cost((x, y), heading, d)

            # only keep it if it beats the best cost we knew
            if new_g < g.get(new_state, math.inf):
                g[new_state] = new_g
                prev[new_state] = state

                # heuristic is computed on (x, y) only, heading doesn't change straight-line distance 
                f = new_g + heuristic(nbr, goal)
                open_set.insert((f, next(counter), new_state))

    # heap ran dry without reaching the goal: no path
    return SearchResult([], math.inf, expanded)


def dijkstra(graph: GridGraph, start, goal) -> SearchResult:
    """Dijkstra is just A* with h = 0. Keep it a one-liner so both share one implementation."""
    return astar(graph, start, goal, heuristic=zero_heuristic)


def reconstruct_path(prev: dict, end_state) -> list:
    """Walk the predecessor dict back from end_state, then reverse.

    Returns a list of (x, y) cells, dropping heading from each state.
    HW10B used a recursive generator; a while loop plus reverse() is fine and
    can't hit Python's recursion limit on long paths (a 100-step route is close).
    """
    path = []
    state = end_state

    # prev[start_state] is None, so the loop stops after adding the start
    while state is not None: 
        path.append((state[0], state[1]))
        state = prev[state]

    # Walked goal -> start, so flip it to start -> goal
    path.reverse()
    return path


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
    # an empty field graph (no threat)
    graph = GridGraph(graph_width, graph_height, turn_penalty=turn_penalty)

    # multi-source BFS from every defender gives the threat map
    threat = build_threat_field(graph, defender_cells, radius=radius)

    # attach the threat map, so step_cost charges it on every step
    graph.threat = threat

    result = astar(graph, start, goal) #search

    return result, threat, graph
