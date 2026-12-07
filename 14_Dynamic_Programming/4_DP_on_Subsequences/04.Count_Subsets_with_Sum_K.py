
# QUESTION:
# Count subsets whose sum is equal to k.
# Return the count modulo 10^9 + 7.

# APPROACH:
# For each element:
# 1. Do not include it.
# 2. Include it if it does not exceed the target.
#
# Special care is required for zero-valued elements.

from typing import List

MOD = 10**9 + 7


# MEMOIZATION
def count_subsets_memoization(
    arr: List[int],
    k: int
) -> int:

    n = len(arr)

    if k < 0:
        return 0

    if n == 0:
        return int(k == 0)

    dp = [[None] * (k + 1) for _ in range(n)]

    def solve(i: int, target: int) -> int:
        if i == 0:
            if target == 0 and arr[0] == 0:
                return 2
            if target == 0 or target == arr[0]:
                return 1
            return 0

        if dp[i][target] is not None:
            return dp[i][target]

        not_take = solve(i - 1, target)
        take = 0

        if arr[i] <= target:
            take = solve(i - 1, target - arr[i])

        dp[i][target] = (take + not_take) % MOD
        return dp[i][target]

    return solve(n - 1, k)


# TABULATION
def count_subsets_tabulation(
    arr: List[int],
    k: int
) -> int:

    n = len(arr)

    if k < 0:
        return 0

    if n == 0:
        return int(k == 0)

    dp = [[0] * (k + 1) for _ in range(n)]

    dp[0][0] = 2 if arr[0] == 0 else 1

    if arr[0] != 0 and arr[0] <= k:
        dp[0][arr[0]] = 1

    for i in range(1, n):
        for target in range(k + 1):
            not_take = dp[i - 1][target]
            take = (
                dp[i - 1][target - arr[i]]
                if arr[i] <= target
                else 0
            )

            dp[i][target] = (take + not_take) % MOD

    return dp[n - 1][k]


# SPACE OPTIMIZATION
def count_subsets_optimized(
    arr: List[int],
    k: int
) -> int:

    if k < 0:
        return 0

    dp = [0] * (k + 1)
    dp[0] = 1

    for num in arr:
        for target in range(k, num - 1, -1):
            dp[target] = (
                dp[target] + dp[target - num]
            ) % MOD

    return dp[k]


# CODE:
if __name__ == "__main__":
    arr = [2, 3, 5, 6, 8, 10]
    k = 10

    print(count_subsets_memoization(arr, k))
    print(count_subsets_tabulation(arr, k))
    print(count_subsets_optimized(arr, k))

    # Expected output:
    # 3
    # 3
    # 3

    # Zero handling:
    print(count_subsets_optimized([0, 0, 1], 1))
    # Expected output: 4


# TIME COMPLEXITY: O(n * k)
# SPACE COMPLEXITY:
# Memoization: O(n * k) + O(n) recursion stack
# Tabulation: O(n * k)
# Optimized: O(k)
