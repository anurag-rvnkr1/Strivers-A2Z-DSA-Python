# QUESTION:
# Implement a Min Heap supporting:
# 1. Insert an element.
# 2. Remove the minimum element.
# 3. Return the minimum element.
#
# A Min Heap is a complete binary tree where every parent
# is smaller than or equal to its children.
#
# APPROACH:
# Use an array representation of a binary heap.
#
# Parent index = (i - 1) // 2
# Left child   = 2 * i + 1
# Right child  = 2 * i + 2
#
# Insert:
# 1. Append the new element.
# 2. Perform bottom-up heapification.
#
# Remove minimum:
# 1. Replace root with the last element.
# 2. Remove the last element.
# 3. Perform top-down heapification.


class MinHeap:

    def __init__(self):
        self.pq = []

    def heapify(self, node: int) -> None:
        n = len(self.pq)
        smallest = node

        left = 2 * node + 1
        right = 2 * node + 2

        if left < n and self.pq[left] < self.pq[smallest]:
            smallest = left

        if right < n and self.pq[right] < self.pq[smallest]:
            smallest = right

        if smallest != node:
            self.pq[node], self.pq[smallest] = (
                self.pq[smallest],
                self.pq[node]
            )

            self.heapify(smallest)

    def bottom_up_heapify(self, node: int) -> None:
        while node > 0:
            parent = (node - 1) // 2

            if self.pq[parent] <= self.pq[node]:
                break

            self.pq[parent], self.pq[node] = (
                self.pq[node],
                self.pq[parent]
            )

            node = parent

    def insert(self, value: int) -> None:
        self.pq.append(value)
        self.bottom_up_heapify(len(self.pq) - 1)

    def remove_min(self) -> int:
        if not self.pq:
            raise IndexError("Cannot remove from an empty heap")

        minimum = self.pq[0]
        last_element = self.pq.pop()

        if self.pq:
            self.pq[0] = last_element
            self.heapify(0)

        return minimum

    def min_element(self) -> int:
        if not self.pq:
            raise IndexError("Heap is empty")

        return self.pq[0]

    def size(self) -> int:
        return len(self.pq)

    def is_empty(self) -> bool:
        return len(self.pq) == 0

    def display(self) -> list[int]:
        return self.pq.copy()


# CODE:
# heap = MinHeap()
#
# heap.insert(10)
# heap.insert(5)
# heap.insert(20)
# heap.insert(2)
#
# print(heap.display())      # [2, 5, 20, 10]
# print(heap.min_element())  # 2
# print(heap.remove_min())   # 2
# print(heap.min_element())  # 5
# print(heap.size())         # 3


# TIME COMPLEXITY:
# insert()       = O(log N)
# remove_min()   = O(log N)
# min_element()  = O(1)
#
# SPACE COMPLEXITY = O(N)
# Heap stores N elements.
