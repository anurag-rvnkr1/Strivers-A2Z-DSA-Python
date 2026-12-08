
# QUESTION:
# Find the length of the Longest Increasing Subsequence.
# The subsequence must be strictly increasing.

# APPROACH:
# 1. Tabulation: O(n^2)
# 2. Binary Search: O(n log n)

from bisect import bisect_left
from typing import List


# TABULATION
def lis_tabulation(nums: List[int]) -> int:
    n = len(nums)

    if n == 0:
        return 0

    dp = [1] * n

    for i in range(n):
        for previous in range(i):
            if nums[previous] < nums[i]:
                dp[i] = max(dp[i], dp[previous] + 1)

    return max(dp)


# BINARY SEARCH
def lis_binary_search(nums: List[int]) -> int:
    tails = []

    for num in nums:
        position = bisect_left(tails, num)

        if position == len(tails):
            tails.append(num)
        else:
            tails[position] = num

    return len(tails)


# CODE:
if __name__ == "__main__":
    nums = [10, 9, 2, 5, 3, 7, 101, 18]

    print("DP:", lis_tabulation(nums))
    print("Binary Search:", lis_binary_search(nums))

    # Expected output:
    # DP: 4
    # Binary Search: 4


# TIME COMPLEXITY:
# Tabulation: O(n^2)
# Binary Search: O(n log n)
#
# SPACE COMPLEXITY:
# Tabulation: O(n)
# Binary Search: O(n)
