# QUESTION:
# Given an array representing a Min Heap, convert it into
# a Max Heap.
#
# Example:
# Input:  [1, 2, 3, 4, 5]
# Output: [5, 4, 3, 1, 2]
#
# Note:
# Different valid Max Heap arrangements are possible.
#
# APPROACH:
# 1. Start from the last internal node.
#    Last internal node = (N // 2) - 1
# 2. Apply max-heapify to each internal node in reverse order.
# 3. Each subtree becomes a valid max heap.
# 4. The resulting array satisfies the Max Heap property.
#
# This is bottom-up heap construction.


def max_heapify(arr: list[int], n: int, node: int) -> None:
    largest = node

    left = 2 * node + 1
    right = 2 * node + 2

    if left < n and arr[left] > arr[largest]:
        largest = left

    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != node:
        arr[node], arr[largest] = arr[largest], arr[node]

        max_heapify(arr, n, largest)


def convert_min_to_max_heap(arr: list[int]) -> list[int]:
    n = len(arr)

    # Start from the last non-leaf node.
    for i in range((n // 2) - 1, -1, -1):
        max_heapify(arr, n, i)

    return arr


# CODE:
# arr = [1, 2, 3, 4, 5]
# print(convert_min_to_max_heap(arr))
# Output: [5, 4, 3, 1, 2]
#
# arr = [3, 5, 9, 6, 8, 20, 10, 12, 18, 9]
# print(convert_min_to_max_heap(arr))
#
# arr = []
# print(convert_min_to_max_heap(arr))  # []


# TIME COMPLEXITY = O(N)
# Bottom-up heap construction takes linear time.
#
# SPACE COMPLEXITY = O(log N)
# Recursive heapify uses call-stack space.
# The conversion itself rearranges the array in place.
