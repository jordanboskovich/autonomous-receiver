"""
main.py - run one scenario end to end. This is what you show in the video demo.

Usage:
    python3 main.py scenarios/slant.json
    python3 main.py scenarios/post.json --save plots/post.png
    python3 main.py scenarios/fade.json --compare      # also run Dijkstra and draw both paths
"""

import argparse
import time

from scenario_loader import load_scenario
from pathfinder import plan_route, dijkstra
from visualizer import plot_route


def main():
    parser = argparse.ArgumentParser(description="Autonomous receiver route planner")
    parser.add_argument("scenario", help="path to a scenario JSON file")
    parser.add_argument("--radius", type=int, default=6, help="threat radius in cells")
    parser.add_argument("--turn-penalty", type=float, default=2.0)
    parser.add_argument("--save", help="save the plot here instead of showing it")
    parser.add_argument("--compare", action="store_true", help="also run Dijkstra")
    args = parser.parse_args()

    # 1. Read the scenario file (our stand-in for UDP telemetry).
    scenario = load_scenario(args.scenario)
    start = scenario.receiver.cell()

    # 2-3. Threat field (multi-source BFS) + A*, all inside plan_route.
    t0 = time.perf_counter()
    result, threat, graph = plan_route(scenario.length, scenario.width,
                                       scenario.defender_cells(), start, scenario.target,
                                       radius=args.radius, turn_penalty=args.turn_penalty)
    astar_time = time.perf_counter() - t0

    # 4. Report.
    print(f"Scenario: {scenario.name} - {scenario.description}")
    print(f"  start {start} -> target {scenario.target}, {len(scenario.defenders)} defenders")
    print(f"  A*:       {len(result.path)} cells, cost {result.cost:.2f}, "
          f"{result.expanded} states expanded, {astar_time * 1000:.1f} ms")

    # 5. Optional Dijkstra baseline on the SAME graph (same threat, same turn penalty).
    d = None
    if args.compare:
        t0 = time.perf_counter()
        d = dijkstra(graph, start, scenario.target)
        dijkstra_time = time.perf_counter() - t0
        print(f"  Dijkstra: {len(d.path)} cells, cost {d.cost:.2f}, "
              f"{d.expanded} states expanded, {dijkstra_time * 1000:.1f} ms")
        # Both are optimal, so the COSTS must match (the paths may differ on ties).
        same = abs(result.cost - d.cost) < 1e-9
        print(f"  Same cost: {same}.  A* expanded {d.expanded / max(result.expanded, 1):.1f}x fewer states.")

    # 6. Plot.
    plot_route(scenario, threat, result, save_path=args.save, compare_result=d)
    if args.save:
        print(f"  Saved plot to {args.save}")


if __name__ == "__main__":
    main()
