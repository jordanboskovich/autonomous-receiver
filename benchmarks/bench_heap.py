"""
bench_heap.py - bootstrap benchmark: your MinHeap vs Python's heapq.

Run from the repo root:  python3 -m benchmarks.bench_heap

Expected result: heapq is several times faster because it's written in C,
but both should grow as O(n log n) for n pushes followed by n pops.
"""

import heapq
import random
import time

import pandas as pd

from min_heap import MinHeap

SIZES = [1_000, 10_000, 100_000]
TRIALS = 3


def time_min_heap(data) -> float:
    """Seconds to insert every item of data, then remove them all."""
    start = time.perf_counter()

    heap = MinHeap()
    for item in data:
        heap.insert(item)

    while heap:
        heap.remove()

    return time.perf_counter() - start

def time_heapq(data) -> float:
    """Same as above, with a plain list plus heapq.heappush / heapq.heappop."""
    start = time.perf_counter()

    heap = []
    for item in data:
        heapq.heappush(heap, item)

    while heap:
        heapq.heappop(heap)

    return time.perf_counter() - start


def time_astar_style(n: int) -> tuple[float, float]:
    """Same test with (priority, counter, (x, y)) tuples, the real A* workload.

    Returns (MinHeap seconds, heapq seconds).
    """
    rng = random.Random(0)
    # random.random() is the f value; i is the unique counter tie-breaker;
    # (x, y) is a cell. Tuples are slower to compare than ints, so this is
    # closer to what A* actually does than plain ints are.
    data = [(rng.random(), i, (rng.randrange(100), rng.randrange(50))) for i in range(n)]
    return time_min_heap(data), time_heapq(data)


def main():
    """For each size: take the best of TRIALS runs for each heap and print a pandas table.

    Columns: n | MinHeap (s) | heapq (s) | ratio (MinHeap / heapq)
    """
    rng = random.Random(0)   # fixed seed, so the numbers are repeatable
    rows = []
    for n in SIZES:
        data = [rng.randint(0, 1_000_000) for _ in range(n)]
        # Best of TRIALS, not the average: the minimum is the run least
        # disturbed by other programs, so it is the fairest comparison.
        mine = min(time_min_heap(data) for _ in range(TRIALS))
        lib = min(time_heapq(data) for _ in range(TRIALS))
        tup_mine, tup_lib = min(time_astar_style(n) for _ in range(TRIALS))
        rows.append({
            "n": n,
            "MinHeap (s)": round(mine, 4),
            "heapq (s)": round(lib, 4),
            "ratio": round(mine / lib, 1),
            "MinHeap tuples (s)": round(tup_mine, 4),
            "heapq tuples (s)": round(tup_lib, 4),
            "tuple ratio": round(tup_mine / tup_lib, 1),
        })

    df = pd.DataFrame(rows)
    print("MinHeap vs heapq: n inserts followed by n removes (best of", TRIALS, "runs)")
    print(df.to_string(index=False))
    df.to_csv("benchmarks/heap_results.csv", index=False)
    print("Saved benchmarks/heap_results.csv")


if __name__ == "__main__":
    main()
