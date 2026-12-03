# QUESTION:
# Design a class that continuously receives integers and
# returns the kth largest element after every insertion.
#
# Example:
# k = 3
# nums = [4, 5, 8, 2]
#
# add(3)  -> 4
# add(5)  -> 5
# add(10) -> 5
# add(9)  -> 8
# add(4)  -> 8
#
# APPROACH:
# 1. Maintain a min heap containing the k largest elements.
# 2. Initialize it using the starting numbers.
# 3. Whenever a new number arrives:
#    - Insert it into the heap.
#    - If heap size exceeds k, remove the smallest element.
# 4. The heap root is the kth largest element.
#
# Duplicates count as separate elements.

import heapq

class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        if k <= 0:
            raise ValueError("k must be positive")

        self.k = k
        self.min_heap = []

        for num in nums:
            self.add(num)

    def add(self, val: int) -> int:
        heapq.heappush(self.min_heap, val)

        if len(self.min_heap) > self.k:
            heapq.heappop(self.min_heap)

        # When fewer than k elements exist, this returns
        # the smallest available element.
        return self.min_heap[0]

# CODE:
# kth = KthLargest(3, [4, 5, 8, 2])
#
# print(kth.add(3))   # 4
# print(kth.add(5))   # 5
# print(kth.add(10))  # 5
# print(kth.add(9))   # 8
# print(kth.add(4))   # 8

# TIME COMPLEXITY:
# Constructor = O(N log K)
# add()       = O(log K)
#
# SPACE COMPLEXITY = O(K)
# Heap stores at most K elements.
