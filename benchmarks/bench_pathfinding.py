"""
bench_pathfinding.py - empirical analysis for the README and the video.

Run from the repo root:  python3 -m benchmarks.bench_pathfinding

Three experiments, each saved as a CSV (and optionally a plot):
  1. Grid size:       50x25, 100x50, 200x100   (7 defenders)
  2. Defender count:  1, 3, 7, 11              (100x50 grid)
  3. Correctness and speed vs networkx (turn_penalty = 0 so the costs are comparable)

Measure: time (time.perf_counter) and nodes expanded, for A* and Dijkstra.
"""

import random
import time

import pandas as pd

from grid_graph import GridGraph
from pathfinder import build_threat_field, astar, dijkstra

GRID_SIZES = [(50, 25), (100, 50), (200, 100)]
DEFENDER_COUNTS = [1, 3, 7, 11]
SEED = 20312   # fixed seed, so every run places defenders identically


def random_defenders(n: int, length: int, width: int, rng: random.Random) -> list:
    """n random defender cells, kept away from the start and goal columns.

    TODO: [(rng.randint(length // 5, 4 * length // 5), rng.randint(0, width - 1)) ...]
    """
    raise NotImplementedError


def run_one(length, width, n_defenders, rng) -> dict:
    """Build the graph and threat field, then time A* and Dijkstra from (0, width//2) to (length-1, width//2).

    TODO: return a dict row:
        {'grid': f'{length}x{width}', 'V': length*width, 'defenders': n,
         'astar_s': ..., 'astar_expanded': ..., 'dijkstra_s': ..., 'dijkstra_expanded': ...,
         'same_cost': abs(a.cost - d.cost) < 1e-9}
    """
    raise NotImplementedError


def experiment_grid_size() -> pd.DataFrame:
    # TODO: one row per GRID_SIZES entry, 7 defenders
    raise NotImplementedError


def experiment_defender_count() -> pd.DataFrame:
    # TODO: one row per DEFENDER_COUNTS entry, 100x50 grid
    raise NotImplementedError


def experiment_networkx() -> pd.DataFrame:
    """Your Dijkstra vs networkx.dijkstra_path (and astar_path) on the SAME costs.

    TODO:
    - graph = GridGraph(100, 50, threat=..., turn_penalty=0)
    - G = graph.to_networkx()
    - time nx.dijkstra_path(G, s, t, weight='weight'), and
      nx.astar_path(G, s, t, heuristic=math.dist, weight='weight')
    - compute the cost with nx.path_weight(G, path, 'weight')
    - row: your cost vs networkx cost (they must match), plus both times
    - networkx paths may DIFFER when there are ties; compare costs, not paths
    """
    raise NotImplementedError


def main():
    """Run all three, print each table, and save benchmarks/*.csv.

    Optional: visualizer.plot_benchmark(df, 'V', ['astar_s', 'dijkstra_s'], ...)
    """
    raise NotImplementedError


if __name__ == "__main__":
    main()
