
# QUESTION:
# Find the maximum money that can be robbed from houses
# arranged in a circle without robbing adjacent houses.

# APPROACH:
# Divide the circular problem into two linear problems:
# 1. Exclude the last house.
# 2. Exclude the first house.
#
# Answer = max(case 1, case 2)

from typing import List


# HELPER: SPACE-OPTIMIZED HOUSE ROBBER
def rob_linear(nums: List[int]) -> int:
    prev2 = 0
    prev1 = 0

    for money in nums:
        take = money + prev2
        skip = prev1

        current = max(take, skip)

        prev2 = prev1
        prev1 = current

    return prev1


# MEMOIZATION
def house_robber_2_memoization(nums: List[int]) -> int:
    n = len(nums)

    if n == 0:
        return 0

    if n == 1:
        return nums[0]

    def rob_range(start: int, end: int) -> int:
        dp = [-1] * n

        def solve(index: int) -> int:
            if index < start:
                return 0

            if dp[index] != -1:
                return dp[index]

            take = nums[index] + solve(index - 2)
            skip = solve(index - 1)

            dp[index] = max(take, skip)
            return dp[index]

        return solve(end)

    # Exclude last house.
    case1 = rob_range(0, n - 2)

    # Exclude first house.
    case2 = rob_range(1, n - 1)

    return max(case1, case2)


# TABULATION
def house_robber_2_tabulation(nums: List[int]) -> int:
    n = len(nums)

    if n == 0:
        return 0

    if n == 1:
        return nums[0]

    def rob_range(start: int, end: int) -> int:
        dp = [0] * n

        dp[start] = nums[start]

        for i in range(start + 1, end + 1):
            take = nums[i]

            if i - 2 >= start:
                take += dp[i - 2]

            skip = dp[i - 1]

            dp[i] = max(take, skip)

        return dp[end]

    case1 = rob_range(0, n - 2)
    case2 = rob_range(1, n - 1)

    return max(case1, case2)


# SPACE OPTIMIZATION
def house_robber_2_optimized(nums: List[int]) -> int:
    n = len(nums)

    if n == 0:
        return 0

    if n == 1:
        return nums[0]

    case1 = rob_linear(nums[:-1])
    case2 = rob_linear(nums[1:])

    return max(case1, case2)


# CODE:
if __name__ == "__main__":
    nums = [2, 3, 2]

    print("Memoization:", house_robber_2_memoization(nums))
    print("Tabulation:", house_robber_2_tabulation(nums))
    print("Optimized:", house_robber_2_optimized(nums))

    # Expected output:
    # 3
    # 3
    # 3


# TIME COMPLEXITY:
# Memoization: O(n)
# Tabulation: O(n)
# Optimized: O(n)
#
# SPACE COMPLEXITY:
# Memoization: O(n) DP array + recursion stack
# Tabulation: O(n) DP array
# Optimized: O(n) for the sliced input arrays;
#            O(1) auxiliary space for the DP logic.
