"""Run: python3 -m unittest tests.test_min_heap  (or make test)"""

import math, random
import unittest
from min_heap import MinHeap


class TestMinHeap(unittest.TestCase):

    def test_empty_heap(self):
        """New heap: len == 0 and bool(heap) is False."""
        heap = MinHeap()
        self.assertEqual(len(heap), 0)
        self.assertFalse(bool(heap))

    def test_single_insert(self):
        """Insert 7: len == 1, peek() == 7, remove() == 7, then the heap is empty again."""
        heap = MinHeap()
        heap.insert(7)
        self.assertEqual(heap.peek(), 7)
        self.assertEqual(heap.remove(), 7)
        self.assertFalse(bool(heap))

    def test_pops_in_ascending_order(self):
        """Insert 5, 1, 10, 2, 6 and pop five times; expect [1, 2, 5, 6, 10]."""
        heap = MinHeap()
        heap.insert(5)
        heap.insert(1)
        heap.insert(10)
        heap.insert(2)
        heap.insert(6)
        nums = []
        for i in range(5):
            nums.append(heap.remove())
        self.assertEqual(nums, [1, 2, 5, 6, 10])

    def test_random_matches_sorted(self):
        """Insert 500 random ints (random.seed(0)); popping all of them == sorted(data)."""
        random.seed(0)
        heap = MinHeap()
        data = []
        for i in range(500):
            currNum = random.randint(1, 500)
            data.append(currNum)
            heap.insert(currNum)
        nums = []
        for i in range(len(heap)):
            nums.append(heap.remove())
        self.assertEqual(nums, sorted(data))

    def test_duplicate_priorities(self):
        """Insert 3, 3, 1, 3: pops are [1, 3, 3, 3] and len ends at 0."""
        heap = MinHeap()
        for v in (3, 3, 1, 3):
            heap.insert(v)
        self.assertEqual([heap.remove() for _ in range(4)], [1, 3, 3, 3])
        self.assertEqual(len(heap), 0)

    def test_astar_tuples(self):
        """Insert (2.0, 0, (5, 5)), (1.0, 1, (9, 9)), (2.0, 2, (0, 0)); pop order follows f, then counter."""
        heap = MinHeap()
        heap.insert((2.0, 0, (5, 5)))
        heap.insert((1.0, 1, (9, 9)))
        heap.insert((2.0, 2, (0, 0)))
        # (0, 0) < (5, 5) as cells, but it comes out LAST: the tie on f=2.0 is
        # settled by the counter (0 < 2), so the cells are never compared.
        self.assertEqual([heap.remove()[2] for _ in range(3)], [(9, 9), (5, 5), (0, 0)])

    def test_astar_tuples_with_none(self):
        """States like (x, y, None) never get compared, thanks to the counter."""
        heap = MinHeap()
        heap.insert((1.0, 0, (0, 0, None)))
        heap.insert((1.0, 1, (0, 0, 3)))      # comparing None with 3 would raise TypeError
        self.assertEqual(heap.remove()[2], (0, 0, None))

    def test_peek_does_not_remove(self):
        """peek() twice returns the same value and len does not change."""
        heap = MinHeap()
        for v in (4, 2, 8):
            heap.insert(v)
        self.assertEqual(heap.peek(), 2)
        self.assertEqual(heap.peek(), 2)
        self.assertEqual(len(heap), 3)

    def test_remove_empty_raises(self):
        """with self.assertRaises(IndexError): MinHeap().remove()"""
        with self.assertRaises(IndexError):
            MinHeap().remove()

    def test_peek_empty_raises(self):
        """with self.assertRaises(IndexError): MinHeap().peek()"""
        with self.assertRaises(IndexError):
            MinHeap().peek()

    def test_heap_invariant_holds(self):
        """After many inserts, every parent i satisfies heap_array[i] <= heap_array[2i+1] and heap_array[2i+2] when they exist."""
        rng = random.Random(1)
        heap = MinHeap()
        for _ in range(300):
            heap.insert(rng.randint(0, 100))
        for _ in range(100):           # removes must keep the invariant too
            heap.remove()
        a = heap.heap_array
        for i in range(len(a)):
            for child in (2 * i + 1, 2 * i + 2):
                if child < len(a):
                    self.assertLessEqual(a[i], a[child])


if __name__ == '__main__':
    unittest.main()
