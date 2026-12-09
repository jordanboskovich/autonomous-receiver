# autonomous-receiver

Data structures final project: a smart navigation brain for a football receiver robot. It plots the safest, fastest route to catch a pass while dodging 7 defender robots.

The field is a 100 x 50 ft grid (1 ft cells, so 5,000 nodes). Each defender puts a threat zone around itself, and the planner finds the cheapest route from the receiver to the catch point, where cheap means short, away from defenders, and without a lot of hard cuts. Defender positions come from scenario files (slant, post, fade) that stand in for the wireless telemetry a real robot would get.

![slant route](plots/slant.png)

To run it:
```
pip install -r requirements.txt
make test
python3 main.py scenarios/slant.json
python3 main.py scenarios/fade.json --compare    # also runs Dijkstra and draws both paths
```

## Key points

### Data structures & algorithms
- MinHeap (from my HW09 Huffman heap) is the A* open set. Insert and remove are O(log n), and peek is O(1). 
- Implicit grid graph: neighbors are computed from (x, y) when they're needed instead of being stored in an adjacency list like HW10A. A 100 x 50 field has about 40,000 directed edges, so storing them all would just waste memory.
- Multi-source BFS for the threat field: all 7 defenders go in the queue at distance 0 before the loop starts, so every zone grows outward at the same time. The first defender to reach a cell is the closest one, and each cell gets visited once total instead of once per defender. 
- A\* with a Euclidean heuristic: straight-line distance never overestimates, since threat and turn costs only add to the real cost, so A\* still finds the optimal path. Dijkstra is the same function with h = 0, which made it easy to check that both always find the same cost.
- Hash set + predecessor dict (from HW10B): the closed set gives O(1) average "have I already done this one" checks, and the predecessor dict gets walked backwards from the goal to rebuild the path.
- State = (x, y, heading): the turn penalty depends on which direction you came from, so (x, y) alone isn't enough. If two paths reach the same cell facing different directions, they're different states, or else the search can throw away the path that's actually better.
- Lazy deletion instead of decrease-key: when I find a cheaper way to a state, I push a new copy and skip the old copy when it gets popped, since a basic array heap can't find and update an item efficiently.

### Coding
- one module per piece: `field.py` (positions and the `Bot` class), `min_heap.py`, `grid_graph.py`, `pathfinder.py`, `scenario_loader.py`, `visualizer.py`, and `main.py` to run everything
- 58 unittest tests, one file per module, with Makefile targets in the same style as the homeworks (`make test`, `make test-heap`, `make test-path`, etc.)
- `make demo` regenerates all three scenario plots
- `benchmarks/` has the timing scripts, and they write the CSVs below

## Performance analysis

Big-O:

| Operation | Complexity |
|---|---|
| heap insert / remove | O(log n) |
| heap peek | O(1) |
| multi-source BFS threat field | O(V + E) |
| A\* / Dijkstra | O((V + E) log V), where V counts (x, y, heading) states, so up to 9x the number of cells |
| closed set lookup | O(1) average |

**My MinHeap vs heapq** (n pushes then n pops):

| n | MinHeap (s) | heapq (s) | ratio | MinHeap tuples (s) | heapq tuples (s) | tuple ratio |
|---|---|---|---|---|---|---|
| 1,000 | 0.0035 | 0.0001 | 26.3 | 0.0037 | 0.0002 | 17.7 |
| 10,000 | 0.0499 | 0.0018 | 28.0 | 0.0515 | 0.0031 | 16.9 |
| 100,000 | 0.6485 | 0.0268 | 24.2 | 0.7141 | 0.0492 | 14.5 |

Both scale the same way (10x more items is a little over 10x the time, which is what n log n should look like), but heapq is about 25x faster because it's written in C. The gap shrinks with tuples because then both spend more of their time on comparing tuples, which is the same cost for both.

**A\* vs Dijkstra across grid sizes** (7 random defenders):

| grid | V | BFS (ms) | A\* (s) | A\* expanded | Dijkstra (s) | Dijkstra expanded | ratio | same cost |
|---|---|---|---|---|---|---|---|---|
| 50x25 | 1,250 | 1.32 | 0.0193 | 1,530 | 0.0679 | 6,486 | 4.2 | True |
| 100x50 | 5,000 | 1.94 | 0.2592 | 18,898 | 0.4326 | 35,948 | 1.9 | True |
| 200x100 | 20,000 | 2.17 | 0.0132 | 905 | 1.9096 | 148,901 | 164.5 | True |

**A\* vs Dijkstra across defender counts** (100x50 grid):

| defenders | BFS (ms) | A\* (s) | A\* expanded | Dijkstra (s) | Dijkstra expanded | ratio | same cost |
|---|---|---|---|---|---|---|---|
| 1 | 0.28 | 0.0015 | 100 | 0.4368 | 36,251 | 362.5 | True |
| 3 | 0.76 | 0.0015 | 100 | 0.4302 | 36,176 | 361.8 | True |
| 7 | 1.69 | 0.0132 | 921 | 0.4073 | 33,837 | 36.7 | True |
| 11 | 2.53 | 0.2347 | 16,814 | 0.4542 | 38,480 | 2.3 | True |

Dijkstra's work basically just tracks the size of the grid. It expands more states than there are cells because each cell can show up with up to 9 headings. A\* depends way more on where the defenders end up. When none of them are on the straight line to the goal, A\* walks straight there (100 expansions, which is exactly the length of the field). When a defender blocks the line, the heuristic gets less useful and A\* has to search around it, which is why the 100x50 grid needed more expansions than the 200x100 grid. The costs matched every time, which is the main check that A\* is still optimal.

**My search vs networkx** (turn penalty = 0, since networkx has no idea what heading is):

| grid | my cost | nx cost | match | my Dijkstra (s) | nx Dijkstra (s) | my A\* (s) | nx A\* (s) | nx graph build (s) |
|---|---|---|---|---|---|---|---|---|
| 50x25 | 55.1709 | 55.1709 | True | 0.0592 | 0.0023 | 0.0188 | 0.0007 | 0.0089 |
| 100x50 | 113.9117 | 113.9117 | True | 0.3424 | 0.0126 | 0.2179 | 0.0064 | 0.0360 |
| 200x100 | 199.8284 | 199.8284 | True | 1.5302 | 0.0615 | 0.0128 | 0.0011 | 0.1847 |

Same costs on every grid, so my implementation is correct. networkx is roughly 25x faster. Part of that is heapq versus my heap, but part of it is that my search still tracks heading even with the penalty turned off, so it explores up to 9x more states than networkx does for the same answer. networkx also has to build the whole graph first, which mine doesn't, and on the biggest grid that build takes longer than my A\* search.

## Lessons learned
- the turn penalty was a bigger deal than I expected. Adding one extra cost term meant the search state had to change from (x, y) to (x, y, heading), and then Dijkstra was expanding more states than there are cells on the field
- A\* being "faster" depends a lot on the input. With the same grid, it went from 362x fewer expansions than Dijkstra to only 2x fewer just by adding defenders in the way

## Use of AI
- Gemini notebook (the course tutor) for planning: brainstorming the idea, picking the data structures, and writing the proposal
- Claude Code for setting up the repo and some of the function skeletons, reviewing my code, and generating some of the benchmark/test scripts
- Claude for making the comparison tables in this README

## Other notes (oral exam review)
- min_heap.py: invariant is parent <= child, so the min is always at index 0. Parent is (i - 1) // 2, children are 2i + 1 and 2i + 2. percolate_up after an insert, percolate_down after a remove, both O(log n) because the tree height is log n
- pathfinder.py `build_threat_field`: BFS with every defender in the queue to start. Threat = max_penalty * (1 - dist / (radius + 1)), so it's highest on the defender and fades out to the radius.
- pathfinder.py `astar`: f = g + h. Pop the lowest f, skip it if it's already closed (lazy deletion), stop when (x, y) is the goal, otherwise relax all 8 neighbors. Dijkstra is h = 0
- grid_graph.py `step_cost`: 1 for straight moves, sqrt(2) for diagonals, plus the threat of the cell you're entering, plus the turn penalty if the turn is 90 degrees or more. Everything is >= 0, which Dijkstra and A\* both need
