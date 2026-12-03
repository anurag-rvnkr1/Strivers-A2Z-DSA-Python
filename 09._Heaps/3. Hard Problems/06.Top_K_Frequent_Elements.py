# QUESTION:
# Given an integer array nums, return the k most frequent
# elements.
#
# Example:
# Input:  nums = [1,1,1,2,2,3], k = 2
# Output: [1, 2]
#
# APPROACH:
# 1. Count the frequency of every number.
# 2. Maintain a min heap of size k.
# 3. Store (frequency, value) in the heap.
# 4. If heap size exceeds k, remove the least frequent element.
# 5. Return the elements remaining in the heap.
#
# Tie behavior:
# Equal frequencies are resolved by smaller numeric value
# first when choosing the elements to retain.

import heapq
from collections import Counter

def top_k_frequent(nums: list[int], k: int) -> list[int]:
    if k < 0:
        raise ValueError("k cannot be negative")

    frequency = Counter(nums)

    if k > len(frequency):
        raise ValueError("k cannot exceed number of distinct values")

    if k == 0:
        return []

    min_heap = []

    for num, count in frequency.items():
        heapq.heappush(min_heap, (count, -num))

        if len(min_heap) > k:
            heapq.heappop(min_heap)

    return [-num for count, num in min_heap]

# CODE:
# print(top_k_frequent([1,1,1,2,2,3], 2))
# Output: [1, 2] (order may vary)
#
# print(top_k_frequent([1], 1))  # [1]
# print(top_k_frequent([4,4,4,6,6,7,7,7], 2))
# Output: [4, 7] (order may vary)

# TIME COMPLEXITY = O(N + U log K)
# N = number of input elements.
# U = number of distinct elements.
#
# SPACE COMPLEXITY = O(U + K)
# Frequency map and min heap.
