# QUESTION:
# Given N ropes of different lengths, connect all ropes
# into one rope with minimum total cost.
#
# Cost of joining two ropes = sum of their lengths.
#
# Example:
# Input:  [4, 3, 2, 6]
# Output: 29
#
# Explanation:
# Join 2 and 3 -> cost 5
# Join 4 and 5 -> cost 9
# Join 6 and 9 -> cost 15
# Total cost = 29
#
# APPROACH:
# 1. Insert all rope lengths into a min heap.
# 2. Extract the two shortest ropes.
# 3. Join them and add their combined length to the cost.
# 4. Insert the combined rope back into the heap.
# 5. Repeat until one rope remains.

import heapq

def minimum_cost_to_connect_ropes(ropes: list[int]) -> int:
    if any(length < 0 for length in ropes):
        raise ValueError("Rope lengths cannot be negative")

    if len(ropes) <= 1:
        return 0

    heapq.heapify(ropes)

    total_cost = 0

    while len(ropes) > 1:
        first = heapq.heappop(ropes)
        second = heapq.heappop(ropes)

        combined = first + second

        total_cost += combined

        heapq.heappush(ropes, combined)

    return total_cost

# CODE:
# print(minimum_cost_to_connect_ropes([4, 3, 2, 6]))
# Output: 29
#
# print(minimum_cost_to_connect_ropes([1, 2, 3]))
# Output: 9
#
# print(minimum_cost_to_connect_ropes([5]))  # 0
# print(minimum_cost_to_connect_ropes([]))   # 0

# TIME COMPLEXITY = O(N log N)
# N-1 merge operations, each involving heap operations.
#
# SPACE COMPLEXITY = O(1) AUXILIARY
# The input list is converted into a heap in place.
