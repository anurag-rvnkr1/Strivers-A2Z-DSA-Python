
# QUESTION:
# Find the area of the largest square containing only 1s.

# APPROACH:
# 1. Use DP to calculate the largest square ending at each cell.
# 2. Track the maximum square side length.
# 3. Return maximum side length squared.

from typing import List


# TABULATION
def maximal_square(matrix: List[List[str]]) -> int:
    if not matrix or not matrix[0]:
        return 0

    rows = len(matrix)
    cols = len(matrix[0])

    dp = [[0] * (cols + 1) for _ in range(rows + 1)]
    max_side = 0

    for i in range(1, rows + 1):
        for j in range(1, cols + 1):

            if str(matrix[i - 1][j - 1]) == "1":
                dp[i][j] = 1 + min(
                    dp[i - 1][j],      # Top
                    dp[i][j - 1],      # Left
                    dp[i - 1][j - 1]   # Diagonal
                )

                max_side = max(max_side, dp[i][j])

    return max_side * max_side


# SPACE OPTIMIZATION
def maximal_square_optimized(
    matrix: List[List[str]]
) -> int:

    if not matrix or not matrix[0]:
        return 0

    rows = len(matrix)
    cols = len(matrix[0])

    prev = [0] * (cols + 1)
    max_side = 0

    for i in range(1, rows + 1):
        curr = [0] * (cols + 1)

        for j in range(1, cols + 1):

            if str(matrix[i - 1][j - 1]) == "1":
                curr[j] = 1 + min(
                    prev[j],
                    curr[j - 1],
                    prev[j - 1]
                )

                max_side = max(max_side, curr[j])

        prev = curr

    return max_side * max_side


# CODE:
if __name__ == "__main__":
    matrix = [
        ["1", "0", "1", "0", "0"],
        ["1", "0", "1", "1", "1"],
        ["1", "1", "1", "1", "1"],
        ["1", "0", "0", "1", "0"]
    ]

    print("Tabulation:", maximal_square(matrix))
    print("Optimized:", maximal_square_optimized(matrix))

    # Expected output:
    # Tabulation: 4
    # Optimized: 4


# TIME COMPLEXITY:
# Tabulation: O(rows * cols)
# Optimized: O(rows * cols)
#
# SPACE COMPLEXITY:
# Tabulation: O(rows * cols)
# Optimized: O(cols)
