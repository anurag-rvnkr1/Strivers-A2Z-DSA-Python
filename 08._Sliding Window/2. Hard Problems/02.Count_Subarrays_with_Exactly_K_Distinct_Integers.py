# QUESTION:
# Given an integer array nums and an integer k, count the
# number of contiguous subarrays containing exactly k
# distinct integers.
#
# Example:
# Input:  nums = [1, 2, 1, 2, 3], k = 2
# Output: 7
#
# APPROACH:
# Directly counting exactly k distinct elements is difficult.
#
# Use the mathematical transformation:
#
# Exactly(K) = AtMost(K) - AtMost(K - 1)
#
# 1. Implement a helper function that counts subarrays with
#    at most k distinct elements.
# 2. Maintain frequencies in a dictionary.
# 3. Shrink the window whenever distinct elements exceed k.
# 4. Add right - left + 1 for every valid window.
# 5. Subtract the at-most counts.


def count_at_most_k_distinct(nums: list[int], k: int) -> int:
    if k < 0:
        return 0

    frequency = {}

    left = 0
    count = 0

    for right, num in enumerate(nums):

        frequency[num] = frequency.get(num, 0) + 1

        while len(frequency) > k:
            left_num = nums[left]

            frequency[left_num] -= 1

            if frequency[left_num] == 0:
                del frequency[left_num]

            left += 1

        count += right - left + 1

    return count


def subarrays_with_k_distinct(nums: list[int], k: int) -> int:
    if k <= 0:
        return 0

    return (
        count_at_most_k_distinct(nums, k)
        - count_at_most_k_distinct(nums, k - 1)
    )


# CODE:
# print(subarrays_with_k_distinct([1, 2, 1, 2, 3], 2))
# Output: 7
#
# print(subarrays_with_k_distinct([1, 2, 1, 3, 4], 3))
# Output: 3
#
# print(subarrays_with_k_distinct([1, 1, 1], 1))
# Output: 6
#
# print(subarrays_with_k_distinct([1, 2, 3], 0))
# Output: 0


# TIME COMPLEXITY = O(N)
# Two linear sliding-window traversals.
#
# SPACE COMPLEXITY = O(K)
# Frequency dictionary stores at most k distinct values.
