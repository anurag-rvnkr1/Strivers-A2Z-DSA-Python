# QUESTION:
# Given a circular array, find the next greater element
# for every element.
#
# Example:
# Input:  [1, 2, 1]
# Output: [2, -1, 2]
#
# APPROACH:
# 1. Traverse the array twice using virtual circular indexing.
# 2. Use a decreasing monotonic stack of indices.
# 3. Remove indices whose values are smaller than or equal
#    to the current value.
# 4. During the first pass, store the next greater value.
# 5. Use -1 when no greater element exists.


def next_greater_elements(nums: list[int]) -> list[int]:
    n = len(nums)

    if n == 0:
        return []

    result = [-1] * n
    stack = []

    for i in range(2 * n - 1, -1, -1):
        index = i % n

        while stack and nums[stack[-1]] <= nums[index]:
            stack.pop()

        if i < n and stack:
            result[index] = nums[stack[-1]]

        stack.append(index)

    return result


# CODE:
# print(next_greater_elements([1, 2, 1]))
# Output: [2, -1, 2]
#
# print(next_greater_elements([3, 8, 4, 1, 2]))
# Output: [8, -1, 8, 2, 3]
#
# print(next_greater_elements([5, 4, 3]))
# Output: [-1, 5, 5]


# TIME COMPLEXITY = O(N)
# Each index is pushed and popped at most once per traversal scheme.
#
# SPACE COMPLEXITY = O(N)
# Result array and stack.
