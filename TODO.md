# Project checklist

Work top to bottom. Each step: fill in the TODOs, write its tests (replace
`self.skipTest("TODO")`), then run `make test`. The skip count is what's left.

★ = core code you'll be orally examined on. Write it yourself; ask Claude to review.
◆ = support code. Fine to have Claude generate it.

## 1. Bootstrap
- [ ] ★ `min_heap.py`: `peek`, `__bool__`, empty `remove` raises `IndexError` → `make test-heap`
- [ ] ◆ `benchmarks/bench_heap.py`: MinHeap vs heapq → `make bench-heap`
- [ ] ★ `field.py` `Bot` → `make test-bot`
- [ ] ★ `grid_graph.py` → `make test-grid`

## 2. Minimal working version
- [ ] ★ `pathfinder.py` `build_threat_field` (multi-source BFS) → `make test-threat`
- [ ] ★ `pathfinder.py` `euclidean`, `reconstruct_path`, `astar`, `dijkstra` → `make test-path`
- [ ] ◆ `scenario_loader.py` → `make test-scenario`
- [ ] ◆ `visualizer.py` `plot_route`
- [ ] ◆ `main.py` → `python3 main.py scenarios/slant.json`
- [ ] **Commit. At this point you have a passing project.**

## 3. Analysis
- [ ] ★ `grid_graph.py` `to_networkx` + `test_matches_networkx`
- [ ] ◆ `benchmarks/bench_pathfinding.py` → `make bench-path`
- [ ] ◆ `make demo` → plots for the README and the video

## 4. Deliver
- [ ] README: fill in every TODO section (at least 150 words), and paste the benchmark tables
- [ ] Record the 2–5 minute video: run `make demo`, walk through one plot, then A* vs Dijkstra numbers
- [ ] Oral exam review: README "Other notes" + percolate_up/down + astar by hand

## Optional extensions (only after section 4)
- [ ] Octile heuristic vs Euclidean (fewer expansions?)
- [ ] Dynamic defenders: replan each time step from a scenario timeline
- [ ] Impassable defender cells + Risk 1 shrinking-radius fallback in `plan_route`
