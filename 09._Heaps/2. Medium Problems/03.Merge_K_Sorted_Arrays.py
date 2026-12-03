# QUESTION:
# Given K sorted arrays, merge them into one sorted array.
#
# Example:
# Input:
# [
#   [1, 4, 7],
#   [2, 5, 8],
#   [3, 6, 9]
# ]
#
# Output: [1,2,3,4,5,6,7,8,9]
#
# APPROACH:
# 1. Insert the first element of every non-empty array into a min heap.
# 2. Each heap entry stores:
#    (value, array_index, element_index)
# 3. Remove the smallest entry and append its value.
# 4. Insert the next element from the same array if available.
# 5. Continue until the heap becomes empty.


import heapq


def merge_k_sorted_arrays(arrays: list[list[int]]) -> list[int]:
    min_heap = []
    result = []

    # Insert the first element of every non-empty array.
    for array_index, arr in enumerate(arrays):
        if arr:
            heapq.heappush(
                min_heap,
                (arr[0], array_index, 0)
            )

    while min_heap:
        value, array_index, element_index = heapq.heappop(min_heap)

        result.append(value)

        next_index = element_index + 1

        if next_index < len(arrays[array_index]):
            next_value = arrays[array_index][next_index]

            heapq.heappush(
                min_heap,
                (next_value, array_index, next_index)
            )

    return result


# CODE:
# arrays = [
#     [1, 4, 7],
#     [2, 5, 8],
#     [3, 6, 9]
# ]
# print(merge_k_sorted_arrays(arrays))
# Output: [1,2,3,4,5,6,7,8,9]
#
# print(merge_k_sorted_arrays([[1, 3], [], [2, 4]]))
# Output: [1, 2, 3, 4]


# TIME COMPLEXITY = O(N log K)
# N = total number of elements across all arrays.
# K = number of arrays.
#
# SPACE COMPLEXITY = O(K) AUXILIARY
# Heap stores at most one element from each array.
# Output requires O(N) additional space.
