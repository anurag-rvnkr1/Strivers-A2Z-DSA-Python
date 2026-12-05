
# QUESTION:
# Find the minimum falling path sum in a square matrix.
# Start from any first-row cell.
# Move down, diagonally left, or diagonally right.

# APPROACH:
# 1. Memoization
# 2. Tabulation
# 3. Space Optimization

from typing import List


# MEMOIZATION
def falling_path_memoization(
    matrix: List[List[int]]
) -> int:

    n = len(matrix)

    if n == 0:
        return 0

    dp = [[None] * n for _ in range(n)]

    def solve(i: int, j: int) -> int:
        if j < 0 or j >= n:
            return float("inf")

        if i == 0:
            return matrix[0][j]

        if dp[i][j] is not None:
            return dp[i][j]

        up = solve(i - 1, j)
        left_diagonal = solve(i - 1, j - 1)
        right_diagonal = solve(i - 1, j + 1)

        dp[i][j] = matrix[i][j] + min(
            up,
            left_diagonal,
            right_diagonal
        )

        return dp[i][j]

    return min(solve(n - 1, j) for j in range(n))


# TABULATION
def falling_path_tabulation(
    matrix: List[List[int]]
) -> int:

    n = len(matrix)

    if n == 0:
        return 0

    dp = [[0] * n for _ in range(n)]

    # Base case: first row.
    dp[0] = matrix[0][:]

    for i in range(1, n):
        for j in range(n):

            up = dp[i - 1][j]

            left_diagonal = (
                dp[i - 1][j - 1]
                if j > 0
                else float("inf")
            )

            right_diagonal = (
                dp[i - 1][j + 1]
                if j < n - 1
                else float("inf")
            )

            dp[i][j] = matrix[i][j] + min(
                up,
                left_diagonal,
                right_diagonal
            )

    return min(dp[n - 1])


# SPACE OPTIMIZATION
def falling_path_optimized(
    matrix: List[List[int]]
) -> int:

    n = len(matrix)

    if n == 0:
        return 0

    prev = matrix[0][:]

    for i in range(1, n):
        current = [0] * n

        for j in range(n):

            up = prev[j]

            left_diagonal = (
                prev[j - 1]
                if j > 0
                else float("inf")
            )

            right_diagonal = (
                prev[j + 1]
                if j < n - 1
                else float("inf")
            )

            current[j] = matrix[i][j] + min(
                up,
                left_diagonal,
                right_diagonal
            )

        prev = current

    return min(prev)


# CODE:
if __name__ == "__main__":
    matrix = [
        [2, 1, 3],
        [6, 5, 4],
        [7, 8, 9]
    ]

    print(falling_path_memoization(matrix))
    print(falling_path_tabulation(matrix))
    print(falling_path_optimized(matrix))

    # Expected output:
    # 13
    # 13
    # 13


# TIME COMPLEXITY:
# All approaches: O(n^2)
#
# SPACE COMPLEXITY:
# Memoization: O(n^2) DP + O(n) recursion stack
# Tabulation: O(n^2)
# Optimized: O(n)
