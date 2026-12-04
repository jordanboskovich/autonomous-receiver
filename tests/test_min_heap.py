"""Run: python3 -m unittest tests.test_min_heap  (or make test)"""

import math
import unittest
from min_heap import MinHeap


class TestMinHeap(unittest.TestCase):

    def test_empty_heap(self):
        """New heap: len == 0 and bool(heap) is False."""
        self.skipTest("TODO")

    def test_single_insert(self):
        """Insert 7: len == 1, peek() == 7, remove() == 7, then the heap is empty again."""
        self.skipTest("TODO")

    def test_pops_in_ascending_order(self):
        """Insert 5, 1, 10, 2, 6 and pop five times; expect [1, 2, 5, 6, 10]."""
        self.skipTest("TODO")

    def test_random_matches_sorted(self):
        """Insert 500 random ints (random.seed(0)); popping all of them == sorted(data)."""
        self.skipTest("TODO")

    def test_duplicate_priorities(self):
        """Insert 3, 3, 1, 3: pops are [1, 3, 3, 3] and len ends at 0."""
        self.skipTest("TODO")

    def test_astar_tuples(self):
        """Insert (2.0, 0, (5, 5)), (1.0, 1, (9, 9)), (2.0, 2, (0, 0)); pop order follows f, then counter."""
        self.skipTest("TODO")

    def test_peek_does_not_remove(self):
        """peek() twice returns the same value and len does not change."""
        self.skipTest("TODO")

    def test_remove_empty_raises(self):
        """with self.assertRaises(IndexError): MinHeap().remove()"""
        self.skipTest("TODO")

    def test_peek_empty_raises(self):
        """with self.assertRaises(IndexError): MinHeap().peek()"""
        self.skipTest("TODO")

    def test_heap_invariant_holds(self):
        """After many inserts, every parent i satisfies heap_array[i] <= heap_array[2i+1] and heap_array[2i+2] when they exist."""
        self.skipTest("TODO")


if __name__ == '__main__':
    unittest.main()
