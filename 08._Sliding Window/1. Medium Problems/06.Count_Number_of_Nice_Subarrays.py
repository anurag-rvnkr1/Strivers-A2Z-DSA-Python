# QUESTION:
# Count the number of subarrays containing exactly k odd numbers.
#
# Example:
# Input:  nums = [1, 1, 2, 1, 1], k = 3
# Output: 2
#
# APPROACH:
# Use the exact-count transformation:
#
# Exactly K = AtMost(K) - AtMost(K - 1)
#
# 1. Create a helper function to count subarrays containing
#    at most k odd numbers.
# 2. Expand the window and count odd values.
# 3. Shrink the window while the odd count exceeds k.
# 4. Add the number of valid subarrays ending at right:
#    right - left + 1.
# 5. Subtract the two at-most counts.


def count_at_most_k_odds(nums: list[int], k: int) -> int:
    if k < 0:
        return 0

    left = 0
    odd_count = 0
    count = 0

    for right, num in enumerate(nums):

        if num % 2 != 0:
            odd_count += 1

        while odd_count > k:
            if nums[left] % 2 != 0:
                odd_count -= 1

            left += 1

        count += right - left + 1

    return count


def number_of_nice_subarrays(nums: list[int], k: int) -> int:
    if k < 0:
        return 0

    return (
        count_at_most_k_odds(nums, k)
        - count_at_most_k_odds(nums, k - 1)
    )


# CODE:
# print(number_of_nice_subarrays([1, 1, 2, 1, 1], 3))  # 2
# print(number_of_nice_subarrays([2, 4, 6], 1))  # 0
# print(number_of_nice_subarrays([1, 3, 5], 1))  # 3


# TIME COMPLEXITY = O(N)
# Two sliding-window traversals.
#
# SPACE COMPLEXITY = O(1)
# Only constant extra variables are used.
