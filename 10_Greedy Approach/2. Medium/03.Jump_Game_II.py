# QUESTION:
# Given an array where nums[i] represents the maximum
# jump length from index i, find the minimum number of
# jumps required to reach the last index.
#
# Example:
# Input:  [2, 3, 1, 1, 4]
# Output: 2
#
# APPROACH:
# Think of each jump as exploring a range of reachable indices.
#
# 1. Maintain:
#    - jumps: jumps taken so far.
#    - current_end: end of the current jump range.
#    - farthest: farthest index reachable from this range.
# 2. Traverse the array.
# 3. Update farthest at every position.
# 4. When reaching current_end, another jump is necessary.
# 5. Update current_end to farthest.
#
# This is a greedy level-by-level traversal.
#
# Assumption: The last index is reachable.


def jump(nums: list[int]) -> int:
    n = len(nums)

    if n <= 1:
        return 0

    jumps = 0
    current_end = 0
    farthest = 0

    for i in range(n - 1):

        if i > farthest:
            raise ValueError("Last index is unreachable")

        farthest = max(farthest, i + nums[i])

        if i == current_end:
            if farthest == current_end:
                raise ValueError("Last index is unreachable")

            jumps += 1
            current_end = farthest

            if current_end >= n - 1:
                return jumps

    return jumps


# CODE:
# print(jump([2, 3, 1, 1, 4]))  # 2
# print(jump([2, 3, 0, 1, 4]))  # 2
# print(jump([1, 1, 1, 1]))  # 3
# print(jump([0]))  # 0


# TIME COMPLEXITY = O(N)
# One traversal of the array.
#
# SPACE COMPLEXITY = O(1)
# Constant extra variables.
