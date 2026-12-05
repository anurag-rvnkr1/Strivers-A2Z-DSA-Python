
# QUESTION:
# Count unique paths in a grid with obstacles.
# Move only right or down.
# grid[i][j] == 1 means blocked.

# APPROACH:
# 1. Memoization
# 2. Tabulation
# 3. Space Optimization

from typing import List


# MEMOIZATION
def unique_paths_obstacles_memoization(
    obstacle_grid: List[List[int]]
) -> int:

    m = len(obstacle_grid)

    if m == 0:
        return 0

    n = len(obstacle_grid[0])

    if n == 0:
        return 0

    dp = [[-1] * n for _ in range(m)]

    def solve(i: int, j: int) -> int:
        if i < 0 or j < 0:
            return 0

        if obstacle_grid[i][j] == 1:
            return 0

        if i == 0 and j == 0:
            return 1

        if dp[i][j] != -1:
            return dp[i][j]

        dp[i][j] = (
            solve(i - 1, j)
            + solve(i, j - 1)
        )

        return dp[i][j]

    return solve(m - 1, n - 1)


# TABULATION
def unique_paths_obstacles_tabulation(
    obstacle_grid: List[List[int]]
) -> int:

    m = len(obstacle_grid)

    if m == 0 or not obstacle_grid[0]:
        return 0

    n = len(obstacle_grid[0])
    dp = [[0] * n for _ in range(m)]

    for i in range(m):
        for j in range(n):

            if obstacle_grid[i][j] == 1:
                dp[i][j] = 0
                continue

            if i == 0 and j == 0:
                dp[i][j] = 1
                continue

            top = dp[i - 1][j] if i > 0 else 0
            left = dp[i][j - 1] if j > 0 else 0

            dp[i][j] = top + left

    return dp[m - 1][n - 1]


# SPACE OPTIMIZATION
def unique_paths_obstacles_optimized(
    obstacle_grid: List[List[int]]
) -> int:

    m = len(obstacle_grid)

    if m == 0 or not obstacle_grid[0]:
        return 0

    n = len(obstacle_grid[0])
    prev = [0] * n

    for i in range(m):
        current = [0] * n

        for j in range(n):

            if obstacle_grid[i][j] == 1:
                current[j] = 0
                continue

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
    obstacle_grid = [
        [0, 0, 0],
        [0, 1, 0],
        [0, 0, 0]
    ]

    print(unique_paths_obstacles_memoization(obstacle_grid))
    print(unique_paths_obstacles_tabulation(obstacle_grid))
    print(unique_paths_obstacles_optimized(obstacle_grid))

    # Expected output:
    # 2
    # 2
    # 2


# TIME COMPLEXITY:
# All approaches: O(m * n)
#
# SPACE COMPLEXITY:
# Memoization: O(m * n) DP + O(m + n) recursion stack
# Tabulation: O(m * n)
# Optimized: O(n)
