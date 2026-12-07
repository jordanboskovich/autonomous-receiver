"""
min_heap.py - array-based binary min-heap priority queue.

Starting point: HW09 (Huffman Code) MinHeap, adapted from the zyBook MaxHeap.
Bootstrap extension for the final project: used as the A*/Dijkstra open set.

Index math:   parent = (i - 1) // 2    left = 2i + 1    right = 2i + 2
Invariant:    heap_array[parent] <= heap_array[child]  (smallest item at index 0)
"""


class MinHeap:
    def __init__(self):
        self.heap_array = []
        
    def percolate_up(self, node_index):
        while node_index > 0:
            # compute the parent node's index
            parent_index = (node_index - 1) // 2

            # check for a violation of the min heap property
            if self.heap_array[node_index] >= self.heap_array[parent_index]:
                # no violation, so percolate up is done
                return
            else:
                # swap heap_array[node_index] and heap_array[parent_index]
                temp = self.heap_array[node_index]
                self.heap_array[node_index] = self.heap_array[parent_index]
                self.heap_array[parent_index] = temp

                # continue the loop from the parent node
                node_index = parent_index

    def percolate_down(self, node_index):
        child_index = 2 * node_index + 1
        value = self.heap_array[node_index]

        while child_index < len(self.heap_array):
            # find the min among the node and all the node's children
            min_value = value
            min_index = -1
            i = 0
            while i < 2 and i + child_index < len(self.heap_array):
                if self.heap_array[i + child_index] < min_value:
                    min_value = self.heap_array[i + child_index]
                    min_index = i + child_index
                i = i + 1

            # check for a violation of the min heap property
            if min_value == value:
                return 
            else:
                # swap heap_array[node_index] and heap_array[min_index]
                temp = self.heap_array[node_index]
                self.heap_array[node_index] = self.heap_array[min_index]
                self.heap_array[min_index] = temp

                # continue loop from the min index node
                node_index = min_index
                child_index = 2 * node_index + 1

    def insert(self, value):
        # add the new value to the end of the array
        self.heap_array.append(value)

        # percolate up from the last index to restore heap property
        self.percolate_up(len(self.heap_array) - 1)
        
    def remove(self):
        # if the heap is empty, raise IndexError 
        if self.heap_array[0] is None:
            raise IndexError 

        # save the min value from the root of the heap
        min_value = self.heap_array[0]

        # move the last item in the array to index 0
        replace_value = self.heap_array.pop()
        if len(self.heap_array) > 0:
            self.heap_array[0] = replace_value

            # percolate down to restore min heap property
            self.percolate_down(0)

        # return min value
        return min_value
    
    def __len__(self):
        return len(self.heap_array)

    # ---------------------------------------------------------------------
    # Bootstrap extensions (TODO: implement these)
    # ---------------------------------------------------------------------

    def peek(self):
        """Return the smallest item WITHOUT removing it.

        - Raise IndexError if the heap is empty (same as remove()).
        - The minimum is always at index 0 (heap invariant).
        - Complexity: O(1). Nothing moves, so no percolating.
        """
        if self.heap_array[0] is None:
            raise IndexError

        return self.heap_array[0]

    def __bool__(self):
        """Return True if the heap has items, False if it is empty.

        Lets A* write `while open_set:` instead of `while len(open_set) > 0:`.
        - Complexity: O(1).
        """
        if len(self.heap_array) > 0:
            return True
        else:
            return False

    # NOTE on (priority, counter, item) tuples for A*:
    # No new method is needed. Python compares tuples left to right, so
    # insert((f, count, (x, y))) orders by f first and then by count. Because
    # count is unique, the comparison never reaches the (x, y) cell. The caller
    # (Pathfinder) keeps the counter, e.g. via itertools.count().
