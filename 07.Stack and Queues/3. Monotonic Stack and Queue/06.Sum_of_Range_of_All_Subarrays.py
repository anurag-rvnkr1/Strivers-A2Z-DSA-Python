# QUESTION:
# Find the sum of the ranges of every contiguous subarray.
#
# Range of a subarray = Maximum element - Minimum element.
#
# Example:
# Input:  [1, 2, 3]
# Output: 4
#
# Explanation:
# [1]       -> 0
# [2]       -> 0
# [3]       -> 0
# [1,2]     -> 1
# [2,3]     -> 1
# [1,2,3]   -> 2
# Total = 4
#
# APPROACH:
# Calculate the total contribution of every element as a maximum
# and subtract its total contribution as a minimum.
#
# For minimum contribution:
#   Previous strictly smaller, next smaller-or-equal.
#
# For maximum contribution:
#   Previous strictly greater, next greater-or-equal.
#
# Contribution = value * left choices * right choices.

def subarray_ranges(nums: list[int]) -> int:
    n = len(nums)

    previous_smaller = [-1] * n
    next_smaller = [n] * n

    previous_greater = [-1] * n
    next_greater = [n] * n

    stack = []

    # Previous strictly smaller.
    for i in range(n):
        while stack and nums[stack[-1]] > nums[i]:
            stack.pop()

        previous_smaller[i] = stack[-1] if stack else -1
        stack.append(i)

    stack.clear()

    # Next smaller-or-equal.
    for i in range(n - 1, -1, -1):
        while stack and nums[stack[-1]] >= nums[i]:
            stack.pop()

        next_smaller[i] = stack[-1] if stack else n
        stack.append(i)

    stack.clear()

    # Previous strictly greater.
    for i in range(n):
        while stack and nums[stack[-1]] < nums[i]:
            stack.pop()

        previous_greater[i] = stack[-1] if stack else -1
        stack.append(i)

    stack.clear()

    # Next greater-or-equal.
    for i in range(n - 1, -1, -1):
        while stack and nums[stack[-1]] <= nums[i]:
            stack.pop()

        next_greater[i] = stack[-1] if stack else n
        stack.append(i)

    total = 0

    for i in range(n):
        min_left = i - previous_smaller[i]
        min_right = next_smaller[i] - i

        max_left = i - previous_greater[i]
        max_right = next_greater[i] - i

        max_contribution = nums[i] * max_left * max_right
        min_contribution = nums[i] * min_left * min_right

        total += max_contribution - min_contribution

    return total

# CODE:
# print(subarray_ranges([1, 2, 3]))  # 4
# print(subarray_ranges([1, 3, 3]))  # 4
# print(subarray_ranges([4, -2, -3, 4, 1]))  # 59

# TIME COMPLEXITY = O(N)
# Four monotonic stack traversals and one contribution pass.
#
# SPACE COMPLEXITY = O(N)
# Boundary arrays and stack.
