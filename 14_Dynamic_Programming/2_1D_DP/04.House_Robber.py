
# QUESTION:
# Find the maximum money that can be robbed without
# robbing two adjacent houses.

# APPROACH:
# At every house, choose between:
# 1. Take: Rob this house + best result from two houses back.
# 2. Skip: Carry forward the best result from previous house.

from typing import List


# RECURSION
def house_robber_recursive(
    index: int,
    nums: List[int]
) -> int:

    if index < 0:
        return 0

    take = nums[index] + house_robber_recursive(
        index - 2, nums
    )

    skip = house_robber_recursive(index - 1, nums)

    return max(take, skip)


# MEMOIZATION
def house_robber_memoization(nums: List[int]) -> int:
    n = len(nums)

    dp = [-1] * n

    def solve(index: int) -> int:
        if index < 0:
            return 0

        if dp[index] != -1:
            return dp[index]

        take = nums[index] + solve(index - 2)
        skip = solve(index - 1)

        dp[index] = max(take, skip)
        return dp[index]

    return solve(n - 1)


# TABULATION
def house_robber_tabulation(nums: List[int]) -> int:
    n = len(nums)

    if n == 0:
        return 0

    dp = [0] * n
    dp[0] = nums[0]

    for i in range(1, n):
        take = nums[i]

        if i > 1:
            take += dp[i - 2]

        skip = dp[i - 1]

        dp[i] = max(take, skip)

    return dp[n - 1]


# SPACE OPTIMIZATION
def house_robber_optimized(nums: List[int]) -> int:
    prev2 = 0
    prev1 = 0

    for money in nums:
        take = money + prev2
        skip = prev1

        current = max(take, skip)

        prev2 = prev1
        prev1 = current

    return prev1


# CODE:
if __name__ == "__main__":
    nums = [1, 2, 3, 1]

    print("Recursion:", house_robber_recursive(len(nums) - 1, nums))
    print("Memoization:", house_robber_memoization(nums))
    print("Tabulation:", house_robber_tabulation(nums))
    print("Optimized:", house_robber_optimized(nums))

    # Expected output:
    # 4
    # 4
    # 4
    # 4


# TIME COMPLEXITY:
# Recursion: O(2^n)
# Memoization: O(n)
# Tabulation: O(n)
# Optimized: O(n)
#
# SPACE COMPLEXITY:
# Recursion: O(n) recursion stack
# Memoization: O(n) DP array + recursion stack
# Tabulation: O(n)
# Optimized: O(1)
