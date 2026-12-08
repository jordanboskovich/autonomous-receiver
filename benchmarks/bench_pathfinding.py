"""
bench_pathfinding.py - empirical analysis for the README and the video.

Run from the repo root:  python3 -m benchmarks.bench_pathfinding

Three experiments, each saved as a CSV (and a plot):
  1. Grid size:       50x25, 100x50, 200x100   (7 defenders)
  2. Defender count:  1, 3, 7, 11              (100x50 grid)
  3. Correctness and speed vs networkx (turn_penalty = 0 so the costs are comparable)

Measure: time (time.perf_counter) and nodes expanded, for A* and Dijkstra.
"""

import math
import os
import random
import time

import networkx as nx
import pandas as pd

from grid_graph import GridGraph
from pathfinder import build_threat_field, astar, dijkstra

GRID_SIZES = [(50, 25), (100, 50), (200, 100)]
DEFENDER_COUNTS = [1, 3, 7, 11]
SEED = 20312   # fixed seed, so every run places defenders identically
TURN_PENALTY = 2.0


def random_defenders(n: int, length: int, width: int, rng: random.Random) -> list:
    """n random defender cells, kept away from the start and goal columns.

    x stays in the middle 60% of the field so a defender never sits on the
    start (x = 0) or goal (x = length - 1).
    """
    return [(rng.randint(length // 5, 4 * length // 5), rng.randint(0, width - 1))
            for _ in range(n)]


def timed(fn, *args):
    """Run fn(*args) once; return (result, seconds)."""
    t0 = time.perf_counter()
    out = fn(*args)
    return out, time.perf_counter() - t0


def run_one(length, width, n_defenders, rng) -> dict:
    """Build the graph and threat field, then time A* and Dijkstra
    from (0, width//2) to (length-1, width//2)."""
    graph = GridGraph(length, width, turn_penalty=TURN_PENALTY)
    defenders = random_defenders(n_defenders, length, width, rng)
    threat, bfs_s = timed(build_threat_field, graph, defenders)
    graph.threat = threat

    start, goal = (0, width // 2), (length - 1, width // 2)
    a, a_s = timed(astar, graph, start, goal)
    d, d_s = timed(dijkstra, graph, start, goal)

    return {
        "grid": f"{length}x{width}",
        "V": length * width,
        "defenders": n_defenders,
        "bfs_ms": round(bfs_s * 1000, 2),
        "astar_s": round(a_s, 4),
        "astar_expanded": a.expanded,
        "dijkstra_s": round(d_s, 4),
        "dijkstra_expanded": d.expanded,
        "expansion_ratio": round(d.expanded / a.expanded, 1),
        # Both are optimal, so their costs must agree. If this is ever False, there's a bug.
        "same_cost": abs(a.cost - d.cost) < 1e-9,
    }


def experiment_grid_size() -> pd.DataFrame:
    """How runtime grows with V (7 defenders each time)."""
    rng = random.Random(SEED)
    return pd.DataFrame([run_one(L, W, 7, rng) for L, W in GRID_SIZES])


def experiment_defender_count() -> pd.DataFrame:
    """How runtime changes with more threat on a fixed 100x50 grid."""
    rng = random.Random(SEED)
    return pd.DataFrame([run_one(100, 50, n, rng) for n in DEFENDER_COUNTS])


def experiment_networkx() -> pd.DataFrame:
    """Our Dijkstra/A* vs networkx.dijkstra_path / astar_path on the SAME costs.

    turn_penalty = 0 because networkx has no notion of heading: with the
    penalty on, the two would be solving different problems.
    networkx paths may DIFFER from ours when there are ties, so we compare COSTS.
    """
    rng = random.Random(SEED)
    rows = []
    for L, W in GRID_SIZES:
        graph = GridGraph(L, W, turn_penalty=0)
        graph.threat = build_threat_field(graph, random_defenders(7, L, W, rng))
        s, t = (0, W // 2), (L - 1, W // 2)

        G, build_s = timed(graph.to_networkx)   # building G is a one-time cost, timed separately

        ours_d, ours_d_s = timed(dijkstra, graph, s, t)
        ours_a, ours_a_s = timed(astar, graph, s, t)
        nx_d_path, nx_d_s = timed(nx.dijkstra_path, G, s, t, "weight")
        t0 = time.perf_counter()
        nx_a_path = nx.astar_path(G, s, t, heuristic=math.dist, weight="weight")
        nx_a_s = time.perf_counter() - t0

        nx_cost = nx.path_weight(G, nx_d_path, "weight")
        rows.append({
            "grid": f"{L}x{W}",
            "our_cost": round(ours_d.cost, 4),
            "nx_cost": round(nx_cost, 4),
            "costs_match": abs(ours_d.cost - nx_cost) < 1e-9
                           and abs(ours_a.cost - nx.path_weight(G, nx_a_path, "weight")) < 1e-9,
            "our_dijkstra_s": round(ours_d_s, 4),
            "nx_dijkstra_s": round(nx_d_s, 4),
            "our_astar_s": round(ours_a_s, 4),
            "nx_astar_s": round(nx_a_s, 4),
            "nx_build_graph_s": round(build_s, 4),
        })
    return pd.DataFrame(rows)


def main():
    """Run all three, print each table, and save benchmarks/*.csv plus plots/."""
    # Imported here so the timing code above never depends on matplotlib (Risk 3).
    from visualizer import plot_benchmark
    os.makedirs("plots", exist_ok=True)

    experiments = [
        ("grid_size", "1. Grid size (7 defenders)", experiment_grid_size),
        ("defender_count", "2. Defender count (100x50 grid)", experiment_defender_count),
        ("networkx", "3. vs networkx (turn_penalty = 0)", experiment_networkx),
    ]
    results = {}
    for key, title, fn in experiments:
        df = fn()
        results[key] = df
        print(f"\n{title}")
        print(df.to_string(index=False))
        df.to_csv(f"benchmarks/{key}_results.csv", index=False)

    plot_benchmark(results["grid_size"], "V", ["astar_s", "dijkstra_s"],
                   "Search time vs grid size", "plots/bench_time_vs_V.png")
    plot_benchmark(results["grid_size"], "V", ["astar_expanded", "dijkstra_expanded"],
                   "States expanded vs grid size", "plots/bench_expanded_vs_V.png")
    print("\nSaved benchmarks/*_results.csv and plots/bench_*.png")


if __name__ == "__main__":
    main()
