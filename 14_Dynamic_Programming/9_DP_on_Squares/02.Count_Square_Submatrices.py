
# QUESTION:
# Count all square submatrices containing only 1s.

# APPROACH:
# 1. Calculate the largest square ending at each cell.
# 2. Add its side length to the answer.
# 3. Sum all DP values.

from typing import List


# TABULATION
def count_squares(matrix: List[List[int]]) -> int:
    if not matrix or not matrix[0]:
        return 0

    rows = len(matrix)
    cols = len(matrix[0])

    dp = [[0] * (cols + 1) for _ in range(rows + 1)]
    total = 0

    for i in range(1, rows + 1):
        for j in range(1, cols + 1):

            if matrix[i - 1][j - 1] == 1:
                dp[i][j] = 1 + min(
                    dp[i - 1][j],
                    dp[i][j - 1],
                    dp[i - 1][j - 1]
                )

                total += dp[i][j]

    return total


# SPACE OPTIMIZATION
def count_squares_optimized(
    matrix: List[List[int]]
) -> int:

    if not matrix or not matrix[0]:
        return 0

    rows = len(matrix)
    cols = len(matrix[0])

    prev = [0] * (cols + 1)
    total = 0

    for i in range(1, rows + 1):
        curr = [0] * (cols + 1)

        for j in range(1, cols + 1):

            if matrix[i - 1][j - 1] == 1:
                curr[j] = 1 + min(
                    prev[j],
                    curr[j - 1],
                    prev[j - 1]
                )

                total += curr[j]

        prev = curr

    return total


# CODE:
if __name__ == "__main__":
    matrix = [
        [0, 1, 1, 1],
        [1, 1, 1, 1],
        [0, 1, 1, 1]
    ]

    print("Tabulation:", count_squares(matrix))
    print("Optimized:", count_squares_optimized(matrix))

    # Expected output:
    # Tabulation: 15
    # Optimized: 15


# TIME COMPLEXITY:
# Tabulation: O(rows * cols)
# Optimized: O(rows * cols)
#
# SPACE COMPLEXITY:
# Tabulation: O(rows * cols)
# Optimized: O(cols)
