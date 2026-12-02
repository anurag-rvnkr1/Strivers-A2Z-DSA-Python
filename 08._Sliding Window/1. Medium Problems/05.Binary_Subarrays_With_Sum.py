# QUESTION:
# Given a binary array nums and an integer goal, count the
# number of non-empty subarrays whose sum equals goal.
#
# Example:
# Input:  nums = [1, 0, 1, 0, 1], goal = 2
# Output: 4
#
# APPROACH:
# Use prefix sums and a frequency dictionary.
#
# If current prefix sum is P, an earlier prefix sum of
# P - goal forms a subarray with the required sum.
#
# 1. Initialize prefix sum to zero.
# 2. Store the frequency of previous prefix sums.
# 3. For each element, update the prefix sum.
# 4. Add the frequency of prefix_sum - goal to the answer.
# 5. Record the current prefix sum.


def num_subarrays_with_sum(nums: list[int], goal: int) -> int:
    prefix_frequency = {0: 1}

    prefix_sum = 0
    count = 0

    for num in nums:
        prefix_sum += num

        count += prefix_frequency.get(
            prefix_sum - goal, 0
        )

        prefix_frequency[prefix_sum] = (
            prefix_frequency.get(prefix_sum, 0) + 1
        )

    return count


# CODE:
# print(num_subarrays_with_sum([1, 0, 1, 0, 1], 2))  # 4
# print(num_subarrays_with_sum([0, 0, 0, 0, 0], 0))  # 15
# print(num_subarrays_with_sum([1, 1, 1], 2))  # 2


# TIME COMPLEXITY = O(N)
# One traversal with average O(1) dictionary operations.
#
# SPACE COMPLEXITY = O(N)
# Prefix sum frequencies.
#
# Note:
# This prefix-sum implementation also works with negative numbers,
# although the original problem specifies a binary array.
