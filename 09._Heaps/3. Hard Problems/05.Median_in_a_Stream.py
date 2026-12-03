# QUESTION:
# Design a data structure that continuously receives integers
# and returns the median of all numbers received so far.
#
# Median:
# - Odd number of elements: middle element.
# - Even number of elements: average of two middle elements.
#
# Example:
# addNum(1)
# addNum(2)
# findMedian() -> 1.5
# addNum(3)
# findMedian() -> 2.0
#
# APPROACH:
# Maintain two heaps:
#
# 1. Max heap:
#    Stores the smaller half of the numbers.
#
# 2. Min heap:
#    Stores the larger half of the numbers.
#
# Maintain these properties:
# - Every element in the lower half <= every element in upper half.
# - Heap sizes differ by at most one.
#
# Python uses a min heap, so negate values for the max heap.

import heapq

class MedianFinder:

    def __init__(self):
        self.lower = []  # Max heap using negative values.
        self.upper = []  # Min heap.

    def addNum(self, num: int) -> None:

        # Insert into the lower half first.
        heapq.heappush(self.lower, -num)

        # Move the largest lower-half number to upper half.
        largest_lower = -heapq.heappop(self.lower)

        heapq.heappush(self.upper, largest_lower)

        # Ensure lower half has equal or one more element.
        if len(self.upper) > len(self.lower):
            smallest_upper = heapq.heappop(self.upper)
            heapq.heappush(self.lower, -smallest_upper)

    def findMedian(self) -> float:
        if not self.lower:
            raise ValueError("No numbers have been added")

        if len(self.lower) > len(self.upper):
            return float(-self.lower[0])

        return (-self.lower[0] + self.upper[0]) / 2.0

# CODE:
# median_finder = MedianFinder()
#
# median_finder.addNum(1)
# median_finder.addNum(2)
# print(median_finder.findMedian())  # 1.5
#
# median_finder.addNum(3)
# print(median_finder.findMedian())  # 2.0
#
# median_finder.addNum(4)
# print(median_finder.findMedian())  # 2.5

# TIME COMPLEXITY:
# addNum()     = O(log N)
# findMedian() = O(1)
#
# SPACE COMPLEXITY = O(N)
# Both heaps together store all inserted numbers.
