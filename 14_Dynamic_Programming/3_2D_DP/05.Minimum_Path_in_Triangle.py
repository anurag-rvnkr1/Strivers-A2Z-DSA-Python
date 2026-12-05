
# QUESTION:
# Find the minimum path sum from the top to the bottom
# of a triangle.
# From position j, move to j or j+1 in the next row.

# APPROACH:
# 1. Memoization
# 2. Tabulation
# 3. Space Optimization

from typing import List


# MEMOIZATION
def triangle_memoization(
    triangle: List[List[int]]
) -> int:

    n = len(triangle)

    if n == 0:
        return 0

    dp = [[None] * len(row) for row in triangle]

    def solve(i: int, j: int) -> int:
        if i == n - 1:
            return triangle[i][j]

        if dp[i][j] is not None:
            return dp[i][j]

        down = solve(i + 1, j)
        diagonal = solve(i + 1, j + 1)

        dp[i][j] = triangle[i][j] + min(down, diagonal)
        return dp[i][j]

    return solve(0, 0)


# TABULATION
def triangle_tabulation(
    triangle: List[List[int]]
) -> int:

    n = len(triangle)

    if n == 0:
        return 0

    dp = [[0] * len(row) for row in triangle]

    # Base case: last row.
    for j in range(n):
        dp[n - 1][j] = triangle[n - 1][j]

    # Calculate from bottom to top.
    for i in range(n - 2, -1, -1):
        for j in range(i + 1):
            down = dp[i + 1][j]
            diagonal = dp[i + 1][j + 1]

            dp[i][j] = (
                triangle[i][j] + min(down, diagonal)
            )

    return dp[0][0]


# SPACE OPTIMIZATION
def triangle_optimized(
    triangle: List[List[int]]
) -> int:

    n = len(triangle)

    if n == 0:
        return 0

    # Start with the last row.
    prev = triangle[-1][:]

    for i in range(n - 2, -1, -1):
        current = [0] * (i + 1)

        for j in range(i + 1):
            current[j] = (
                triangle[i][j]
                + min(prev[j], prev[j + 1])
            )

        prev = current

    return prev[0]


# CODE:
if __name__ == "__main__":
    triangle = [
        [2],
        [3, 4],
        [6, 5, 7],
        [4, 1, 8, 3]
    ]

    print(triangle_memoization(triangle))
    print(triangle_tabulation(triangle))
    print(triangle_optimized(triangle))

    # Expected output:
    # 11
    # 11
    # 11


# TIME COMPLEXITY:
# All approaches: O(n^2)
#
# SPACE COMPLEXITY:
# Memoization: O(n^2) DP + O(n) recursion stack
# Tabulation: O(n^2)
# Optimized: O(n)
