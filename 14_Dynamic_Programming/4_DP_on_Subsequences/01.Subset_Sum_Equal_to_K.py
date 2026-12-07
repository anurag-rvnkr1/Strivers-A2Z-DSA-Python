
# QUESTION:
# Determine whether a subset of arr has sum equal to k.
#
# APPROACH:
# 1. Memoization
# 2. Tabulation
# 3. Space Optimization

from typing import List


# MEMOIZATION
def subset_sum_memoization(arr: List[int], k: int) -> bool:
    n = len(arr)

    if k < 0:
        return False

    if n == 0:
        return k == 0

    dp = [[None] * (k + 1) for _ in range(n)]

    def solve(i: int, target: int) -> bool:
        if target == 0:
            return True

        if i == 0:
            return arr[0] == target

        if dp[i][target] is not None:
            return dp[i][target]

        not_take = solve(i - 1, target)
        take = False

        if arr[i] <= target:
            take = solve(i - 1, target - arr[i])

        dp[i][target] = take or not_take
        return dp[i][target]

    return solve(n - 1, k)


# TABULATION
def subset_sum_tabulation(arr: List[int], k: int) -> bool:
    n = len(arr)

    if k < 0:
        return False

    if n == 0:
        return k == 0

    dp = [[False] * (k + 1) for _ in range(n)]

    for i in range(n):
        dp[i][0] = True

    if arr[0] <= k:
        dp[0][arr[0]] = True

    for i in range(1, n):
        for target in range(1, k + 1):
            not_take = dp[i - 1][target]
            take = (
                dp[i - 1][target - arr[i]]
                if arr[i] <= target
                else False
            )

            dp[i][target] = take or not_take

    return dp[n - 1][k]


# SPACE OPTIMIZATION
def subset_sum_optimized(arr: List[int], k: int) -> bool:
    if k < 0:
        return False

    dp = [False] * (k + 1)
    dp[0] = True

    for num in arr:
        # Descending order ensures each item is used once.
        for target in range(k, num - 1, -1):
            dp[target] = dp[target] or dp[target - num]

    return dp[k]


# CODE:
if __name__ == "__main__":
    arr = [3, 34, 4, 12, 5, 2]
    k = 9

    print(subset_sum_memoization(arr, k))
    print(subset_sum_tabulation(arr, k))
    print(subset_sum_optimized(arr, k))

    # Expected output:
    # True
    # True
    # True


# TIME COMPLEXITY:
# All DP approaches: O(n * k)
#
# SPACE COMPLEXITY:
# Memoization: O(n * k) + O(n) recursion stack
# Tabulation: O(n * k)
# Optimized: O(k)
