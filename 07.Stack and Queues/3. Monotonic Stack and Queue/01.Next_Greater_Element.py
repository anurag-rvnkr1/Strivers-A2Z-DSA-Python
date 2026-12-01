# QUESTION:
# Given nums1 as a subset of nums2, find the next greater element
# for every element in nums1 based on its position in nums2.
# Return -1 if no greater element exists.
#
# Example:
# nums1 = [4, 1, 2]
# nums2 = [1, 3, 4, 2]
# Output: [-1, 3, -1]
#
# APPROACH:
# 1. Traverse nums2 from right to left.
# 2. Maintain a decreasing monotonic stack.
# 3. Remove elements smaller than or equal to the current element.
# 4. The stack top is the next greater element.
# 5. Store answers in a dictionary and build the result for nums1.


def next_greater_element(nums1: list[int], nums2: list[int]) -> list[int]:
    stack = []
    next_greater = {}

    for num in reversed(nums2):
        while stack and stack[-1] <= num:
            stack.pop()

        next_greater[num] = stack[-1] if stack else -1
        stack.append(num)

    return [next_greater.get(num, -1) for num in nums1]


# CODE:
# print(next_greater_element([4, 1, 2], [1, 3, 4, 2]))
# Output: [-1, 3, -1]
#
# print(next_greater_element([2, 4], [1, 2, 3, 4]))
# Output: [3, -1]


# TIME COMPLEXITY = O(N + M)
# N = len(nums1), M = len(nums2).
#
# SPACE COMPLEXITY = O(M)
# Stack and dictionary store information about nums2.
#
# Assumption: nums2 contains distinct values, as in the source problem.
