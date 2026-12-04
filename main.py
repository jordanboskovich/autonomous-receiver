"""
main.py - run one scenario end to end. This is what you show in the video demo.

Usage:
    python3 main.py scenarios/slant.json
    python3 main.py scenarios/post.json --save plots/post.png
    python3 main.py scenarios/fade.json --compare      # also run Dijkstra and draw both paths
"""

import argparse


def main():
    parser = argparse.ArgumentParser(description="Autonomous receiver route planner")
    parser.add_argument("scenario", help="path to a scenario JSON file")
    parser.add_argument("--radius", type=int, default=6, help="threat radius in cells")
    parser.add_argument("--turn-penalty", type=float, default=2.0)
    parser.add_argument("--save", help="save the plot here instead of showing it")
    parser.add_argument("--compare", action="store_true", help="also run Dijkstra")
    args = parser.parse_args()

    # TODO (this is the minimal working version):
    # 1. scenario = load_scenario(args.scenario)
    # 2. graph = GridGraph(scenario.length, scenario.width)
    #    threat = build_threat_field(graph, scenario.defender_cells(), radius=args.radius)
    #    graph.threat = threat; graph.turn_penalty = args.turn_penalty
    #    (or just call plan_route)
    # 3. result = astar(graph, scenario.receiver.cell(), scenario.target)
    # 4. print the scenario name, path length, cost, and nodes expanded
    # 5. if --compare: d = dijkstra(...); print both expansion counts; check the costs match
    # 6. plot_route(scenario, threat, result, save_path=args.save, compare_result=d or None)
    raise NotImplementedError


if __name__ == "__main__":
    main()
