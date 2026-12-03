# QUESTION:
# Given an array of distinct integers and an integer k,
# find the kth smallest element.
#
# Example:
# Input:  arr = [7, 10, 4, 3, 20, 15], k = 3
# Output: 7
#
# APPROACH:
# 1. Maintain a max heap of size k.
# 2. Python heapq only provides a min heap, so store negatives.
# 3. Insert the first k elements.
# 4. For every remaining element:
#    - If it is smaller than the current maximum,
#      replace the maximum.
# 5. The negative root gives the kth smallest element.


import heapq


def find_kth_smallest(arr: list[int], k: int) -> int:
    if not 1 <= k <= len(arr):
        raise ValueError("k must be between 1 and len(arr)")

    max_heap = [-num for num in arr[:k]]
    heapq.heapify(max_heap)

    for num in arr[k:]:
        if num < -max_heap[0]:
            heapq.heapreplace(max_heap, -num)

    return -max_heap[0]


# CODE:
# print(find_kth_smallest([7, 10, 4, 3, 20, 15], 3))
# Output: 7
#
# print(find_kth_smallest([7, 10, 4, 3, 20, 15], 1))
# Output: 3


# TIME COMPLEXITY = O(N log K)
# Heap construction O(K), followed by at most N-K heap updates.
#
# SPACE COMPLEXITY = O(K)
# Max heap stores at most K elements.
