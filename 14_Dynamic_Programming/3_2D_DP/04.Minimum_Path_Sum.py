
# QUESTION:
# Find the minimum path sum from the top-left to
# the bottom-right corner of a grid.
# Movement is restricted to right and down.

# APPROACH:
# 1. Memoization
# 2. Tabulation
# 3. Space Optimization

from typing import List


# MEMOIZATION
def min_path_sum_memoization(
    grid: List[List[int]]
) -> int:

    m = len(grid)

    if m == 0 or not grid[0]:
        return 0

    n = len(grid[0])
    dp = [[None] * n for _ in range(m)]

    def solve(i: int, j: int) -> int:
        if i < 0 or j < 0:
            return float("inf")

        if i == 0 and j == 0:
            return grid[0][0]

        if dp[i][j] is not None:
            return dp[i][j]

        top = solve(i - 1, j)
        left = solve(i, j - 1)

        dp[i][j] = grid[i][j] + min(top, left)
        return dp[i][j]

    return solve(m - 1, n - 1)


# TABULATION
def min_path_sum_tabulation(
    grid: List[List[int]]
) -> int:

    m = len(grid)

    if m == 0 or not grid[0]:
        return 0

    n = len(grid[0])
    dp = [[0] * n for _ in range(m)]

    for i in range(m):
        for j in range(n):

            if i == 0 and j == 0:
                dp[i][j] = grid[i][j]
                continue

            top = dp[i - 1][j] if i > 0 else float("inf")
            left = dp[i][j - 1] if j > 0 else float("inf")

            dp[i][j] = grid[i][j] + min(top, left)

    return dp[m - 1][n - 1]


# SPACE OPTIMIZATION
def min_path_sum_optimized(
    grid: List[List[int]]
) -> int:

    m = len(grid)

    if m == 0 or not grid[0]:
        return 0

    n = len(grid[0])
    prev = [float("inf")] * n

    for i in range(m):
        current = [float("inf")] * n

        for j in range(n):

            if i == 0 and j == 0:
                current[j] = grid[i][j]
                continue

            top = prev[j]
            left = current[j - 1] if j > 0 else float("inf")

            current[j] = grid[i][j] + min(top, left)

        prev = current

    return prev[n - 1]


# CODE:
if __name__ == "__main__":
    grid = [
        [1, 3, 1],
        [1, 5, 1],
        [4, 2, 1]
    ]

    print(min_path_sum_memoization(grid))
    print(min_path_sum_tabulation(grid))
    print(min_path_sum_optimized(grid))

    # Expected output:
    # 7
    # 7
    # 7


# TIME COMPLEXITY:
# All approaches: O(m * n)
#
# SPACE COMPLEXITY:
# Memoization: O(m * n) DP + O(m + n) recursion stack
# Tabulation: O(m * n)
# Optimized: O(n)
