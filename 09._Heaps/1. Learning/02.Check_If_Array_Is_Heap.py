# QUESTION:
# Given an array, check whether it represents a Binary Max Heap.
#
# A Max Heap satisfies:
# Every parent is greater than or equal to its children.
#
# Example:
# Input:  [90, 15, 10, 7, 12, 2]
# Output: True
#
# Input:  [10, 20, 5]
# Output: False
#
# APPROACH:
# 1. Traverse all internal nodes.
# 2. Calculate the left and right child indices.
# 3. Check that no child is greater than its parent.
# 4. If every node satisfies the property, return True.
#
# Only internal nodes need to be checked:
# Range: 0 to (N // 2) - 1.


def is_max_heap(arr: list[int]) -> bool:
    n = len(arr)

    for i in range(n // 2):

        left = 2 * i + 1
        right = 2 * i + 2

        if left < n and arr[i] < arr[left]:
            return False

        if right < n and arr[i] < arr[right]:
            return False

    return True


# CODE:
# print(is_max_heap([90, 15, 10, 7, 12, 2]))
# Output: True
#
# print(is_max_heap([10, 20, 5]))
# Output: False
#
# print(is_max_heap([5, 5, 5]))
# Output: True
#
# print(is_max_heap([]))
# Output: True


# TIME COMPLEXITY = O(N)
# Every internal node is checked once.
#
# SPACE COMPLEXITY = O(1)
# Only index variables are used.
