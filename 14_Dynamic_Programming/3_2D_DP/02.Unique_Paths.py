
# QUESTION:
# Count unique paths from (0, 0) to (m-1, n-1).
# Movement is restricted to right and down.

# APPROACH:
# 1. Memoization
# 2. Tabulation
# 3. Space Optimization


# MEMOIZATION
def unique_paths_memoization(m: int, n: int) -> int:

    if m <= 0 or n <= 0:
        return 0

    dp = [[-1] * n for _ in range(m)]

    def solve(i: int, j: int) -> int:
        if i < 0 or j < 0:
            return 0

        if i == 0 and j == 0:
            return 1

        if dp[i][j] != -1:
            return dp[i][j]

        top = solve(i - 1, j)
        left = solve(i, j - 1)

        dp[i][j] = top + left
        return dp[i][j]

    return solve(m - 1, n - 1)


# TABULATION
def unique_paths_tabulation(m: int, n: int) -> int:

    if m <= 0 or n <= 0:
        return 0

    dp = [[0] * n for _ in range(m)]
    dp[0][0] = 1

    for i in range(m):
        for j in range(n):
            if i == 0 and j == 0:
                continue

            top = dp[i - 1][j] if i > 0 else 0
            left = dp[i][j - 1] if j > 0 else 0

            dp[i][j] = top + left

    return dp[m - 1][n - 1]


# SPACE OPTIMIZATION
def unique_paths_optimized(m: int, n: int) -> int:

    if m <= 0 or n <= 0:
        return 0

    prev = [0] * n

    for i in range(m):
        current = [0] * n

        for j in range(n):
            if i == 0 and j == 0:
                current[j] = 1
                continue

            top = prev[j]
            left = current[j - 1] if j > 0 else 0

            current[j] = top + left

        prev = current

    return prev[n - 1]


# CODE:
if __name__ == "__main__":
    m, n = 3, 7

    print(unique_paths_memoization(m, n))
    print(unique_paths_tabulation(m, n))
    print(unique_paths_optimized(m, n))

    # Expected output:
    # 28
    # 28
    # 28


# TIME COMPLEXITY:
# All approaches: O(m * n)
#
# SPACE COMPLEXITY:
# Memoization: O(m * n) DP + O(m + n) recursion stack
# Tabulation: O(m * n)
# Optimized: O(n)
