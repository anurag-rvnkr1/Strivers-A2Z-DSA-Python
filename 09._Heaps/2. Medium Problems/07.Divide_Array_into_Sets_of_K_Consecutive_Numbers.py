# QUESTION:
# Given an integer array nums and an integer k, determine
# whether it can be divided into groups of exactly k
# consecutive numbers.
#
# Example:
# Input: nums = [1,2,3,3,4,4,5,6], k = 4
# Output: True
#
# Groups:
# [1,2,3,4]
# [3,4,5,6]
#
# APPROACH:
# 1. Check whether the array length is divisible by k.
# 2. Count the frequency of every number.
# 3. Process numbers in ascending order.
# 4. For each available smallest number:
#    - Start a group from that number.
#    - Check the next k-1 consecutive numbers.
#    - Decrease their frequencies.
# 5. Return False if any required number is unavailable.
# 6. Otherwise return True.

from collections import Counter

def is_possible_divide(nums: list[int], k: int) -> bool:
    if k <= 0:
        return False

    if len(nums) % k != 0:
        return False

    frequency = Counter(nums)

    for num in sorted(frequency):

        if frequency[num] == 0:
            continue

        required = frequency[num]

        # Start 'required' groups at this number.
        for current in range(num, num + k):

            if frequency[current] < required:
                return False

            frequency[current] -= required

    return True

# CODE:
# print(is_possible_divide([1,2,3,3,4,4,5,6], 4))
# Output: True
#
# print(is_possible_divide([1,2,3,4], 3))
# Output: False
#
# print(is_possible_divide([3,3,2,2,1,1], 3))
# Output: True
#
# print(is_possible_divide([1,2,3,4,5,6], 2))
# Output: True

# TIME COMPLEXITY = O(N log N)
# Frequency construction is O(N).
# Sorting distinct values is O(U log U).
# Processing group ranges is O(N) overall.
#
# SPACE COMPLEXITY = O(N)
# Frequency dictionary and sorted keys.
