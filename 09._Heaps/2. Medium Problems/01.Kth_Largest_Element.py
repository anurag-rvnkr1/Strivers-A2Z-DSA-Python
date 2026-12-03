# QUESTION:
# Given an integer array nums and an integer k,
# return the kth largest element.
#
# Example:
# Input:  nums = [3,2,1,5,6,4], k = 2
# Output: 5
#
# APPROACH:
# 1. Maintain a min heap of size k.
# 2. Insert the first k elements.
# 3. For each remaining element:
#    - If it is greater than the heap minimum, replace the minimum.
# 4. The heap root is the kth largest element.


import heapq


def find_kth_largest(nums: list[int], k: int) -> int:
    if not 1 <= k <= len(nums):
        raise ValueError("k must be between 1 and len(nums)")

    min_heap = nums[:k]
    heapq.heapify(min_heap)

    for num in nums[k:]:
        if num > min_heap[0]:
            heapq.heapreplace(min_heap, num)

    return min_heap[0]


# CODE:
# print(find_kth_largest([3, 2, 1, 5, 6, 4], 2))  # 5
# print(find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4))
# Output: 4


# TIME COMPLEXITY = O(N log K)
# Heap construction O(K), followed by at most N-K heap updates.
#
# SPACE COMPLEXITY = O(K)
# Min heap stores at most K elements.
