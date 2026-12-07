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

    TODO: build [(random.random(), i, (x, y)) ...], then time both heaps on it.
    """
    raise NotImplementedError


def main():
    """For each size: take the best of TRIALS runs for each heap and print a pandas table.

    Columns: n | MinHeap (s) | heapq (s) | ratio (MinHeap / heapq)
    TODO: also save it with df.to_csv('benchmarks/heap_results.csv', index=False)
    """
    raise NotImplementedError


if __name__ == "__main__":
    main()
