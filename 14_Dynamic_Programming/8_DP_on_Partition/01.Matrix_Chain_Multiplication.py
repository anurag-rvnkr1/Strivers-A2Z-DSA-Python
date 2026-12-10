
# QUESTION:
# Find the minimum scalar multiplication cost for a matrix chain.

# APPROACH:
# 1. Memoization
# 2. Tabulation
# Try every possible partition point k.


# MEMOIZATION
def matrix_chain_memoization(arr: list[int]) -> int:
    n = len(arr)

    if n < 2:
        return 0

    dp = [[None] * n for _ in range(n)]

    def solve(i: int, j: int) -> int:
        if i == j:
            return 0

        if dp[i][j] is not None:
            return dp[i][j]

        minimum = float("inf")

        for k in range(i, j):
            cost = (
                arr[i - 1] * arr[k] * arr[j]
                + solve(i, k)
                + solve(k + 1, j)
            )
            minimum = min(minimum, cost)

        dp[i][j] = minimum
        return minimum

    return solve(1, n - 1)


# TABULATION
def matrix_chain_tabulation(arr: list[int]) -> int:
    n = len(arr)

    if n < 2:
        return 0

    dp = [[0] * n for _ in range(n)]

    # Build intervals from shorter to longer.
    for length in range(2, n):
        for i in range(1, n - length + 1):
            j = i + length - 1
            dp[i][j] = float("inf")

            for k in range(i, j):
                cost = (
                    arr[i - 1] * arr[k] * arr[j]
                    + dp[i][k]
                    + dp[k + 1][j]
                )
                dp[i][j] = min(dp[i][j], cost)

    return dp[1][n - 1]


# CODE:
if __name__ == "__main__":
    arr = [40, 20, 30, 10, 30]

    print(matrix_chain_memoization(arr))
    print(matrix_chain_tabulation(arr))

    # Expected output:
    # 26000
    # 26000


# TIME COMPLEXITY:
# Memoization: O(n^3)
# Tabulation: O(n^3)
#
# SPACE COMPLEXITY:
# Memoization: O(n^2) DP + O(n) recursion stack
# Tabulation: O(n^2)
