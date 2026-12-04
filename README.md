# autonomous-receiver

Data structures final project: a smart navigation brain for a football receiver robot. It plots the safest, fastest route to catch a pass while dodging 7 defender robots.

<!-- TODO: 2-3 sentences: what it does, a screenshot from plots/, and how to run it:
     pip install -r requirements.txt
     make test
     python3 main.py scenarios/slant.json -->

## Key points

### Data structures & algorithms
<!-- TODO: one bullet each, saying WHY it was chosen:
     - MinHeap (from HW09): A* open set, O(log n) insert/remove, (f, counter, state) tuples
     - Implicit grid graph: neighbors computed, not stored
     - Multi-source BFS threat field: O(V + E), one pass for all defenders
     - A* with an admissible Euclidean heuristic; Dijkstra = A* with h = 0
     - Hash set (closed set) + predecessor dict (from HW10B)
     - State = (x, y, heading) because of the turn penalty -->

### Coding
<!-- TODO: module layout, unittest suite + Makefile, scenario files stand in for UDP telemetry -->

## Performance analysis
<!-- TODO: paste the tables from benchmarks/*.csv:
     - MinHeap vs heapq
     - A* vs Dijkstra (time + nodes expanded) across grid sizes and defender counts
     - your Dijkstra vs networkx (same cost? speed?)
     And a Big-O table: heap ops O(log n); BFS O(V + E); A*/Dijkstra O((V + E) log V); set lookup O(1) avg -->

## Lessons learned
<!-- TODO: what took time to debug; anything else of interest -->

## Use of AI
<!-- TODO: Gemini notebook for planning; Claude Code for scaffolding/stubs, code review,
     and generated code for <list which files>; you wrote <list core files> -->

## Other notes (oral exam review)
<!-- TODO: after finishing each component, add 2-4 lines: invariant, complexity, trade-off.
     Critical code to review: min_heap.py (percolate_up/down), pathfinder.py
     (build_threat_field, astar), grid_graph.py (step_cost). -->
