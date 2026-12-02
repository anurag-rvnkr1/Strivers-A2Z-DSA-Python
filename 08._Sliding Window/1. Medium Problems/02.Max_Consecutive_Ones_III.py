# QUESTION:
# Given a binary array and an integer k, find the maximum
# consecutive 1s obtainable by flipping at most k zeros.
#
# Example:
# Input:  nums = [1,1,1,0,0,0,1,1,1,1,0], k = 2
# Output: 6
#
# APPROACH:
# 1. Expand the window using the right pointer.
# 2. Count the zeros inside the window.
# 3. If zeros exceed k, shrink the window from the left.
# 4. Track the maximum valid window length.


def longest_ones(nums: list[int], k: int) -> int:
    if k < 0:
        raise ValueError("k cannot be negative")

    left = 0
    zero_count = 0
    max_length = 0

    for right in range(len(nums)):

        if nums[right] == 0:
            zero_count += 1

        while zero_count > k:
            if nums[left] == 0:
                zero_count -= 1

            left += 1

        max_length = max(max_length, right - left + 1)

    return max_length


# CODE:
# print(longest_ones([1,1,1,0,0,0,1,1,1,1,0], 2))  # 6
# print(longest_ones([0,0,1,1,1,0,0], 0))  # 3
# print(longest_ones([0,0,0], 3))  # 3


# TIME COMPLEXITY = O(N)
# Each pointer moves through the array at most once.
#
# SPACE COMPLEXITY = O(1)
# Only a few variables are used.
