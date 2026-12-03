# QUESTION:
# Given an array where nums[i] represents the maximum jump
# length from index i, determine whether the last index
# is reachable from the first index.
#
# Example:
# Input:  [2, 3, 1, 1, 4]
# Output: True
#
# APPROACH:
# 1. Maintain the farthest index reachable so far.
# 2. Traverse the array from left to right.
# 3. If the current index is greater than farthest,
#    it cannot be reached. Return False.
# 4. Otherwise, update farthest:
#    max(farthest, current_index + nums[current_index]).
# 5. Return True if traversal completes.


def can_jump(nums: list[int]) -> bool:
    farthest = 0

    for i, jump in enumerate(nums):

        if i > farthest:
            return False

        farthest = max(farthest, i + jump)

        if farthest >= len(nums) - 1:
            return True

    return len(nums) <= 1


# CODE:
# print(can_jump([2, 3, 1, 1, 4]))  # True
# print(can_jump([3, 2, 1, 0, 4]))  # False
# print(can_jump([0]))  # True
# print(can_jump([0, 1]))  # False


# TIME COMPLEXITY = O(N)
# Each position is visited at most once.
#
# SPACE COMPLEXITY = O(1)
# Only one variable is maintained.
