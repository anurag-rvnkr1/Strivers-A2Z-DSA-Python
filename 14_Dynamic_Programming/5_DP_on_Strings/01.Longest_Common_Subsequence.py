
# QUESTION:
# Find the length of the Longest Common Subsequence
# between two strings.

# APPROACH:
# 1. Memoization
# 2. Tabulation
# 3. Space Optimization


# MEMOIZATION
def lcs_memoization(text1: str, text2: str) -> int:
    n, m = len(text1), len(text2)
    dp = [[-1] * m for _ in range(n)]

    def solve(i: int, j: int) -> int:
        if i < 0 or j < 0:
            return 0

        if dp[i][j] != -1:
            return dp[i][j]

        if text1[i] == text2[j]:
            dp[i][j] = 1 + solve(i - 1, j - 1)
        else:
            dp[i][j] = max(
                solve(i - 1, j),
                solve(i, j - 1)
            )

        return dp[i][j]

    return solve(n - 1, m - 1)


# TABULATION
def lcs_tabulation(text1: str, text2: str) -> int:
    n, m = len(text1), len(text2)
    dp = [[0] * (m + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
            else:
                dp[i][j] = max(
                    dp[i - 1][j],
                    dp[i][j - 1]
                )

    return dp[n][m]


# SPACE OPTIMIZATION
def lcs_optimized(text1: str, text2: str) -> int:
    n, m = len(text1), len(text2)
    prev = [0] * (m + 1)

    for i in range(1, n + 1):
        curr = [0] * (m + 1)

        for j in range(1, m + 1):
            if text1[i - 1] == text2[j - 1]:
                curr[j] = 1 + prev[j - 1]
            else:
                curr[j] = max(prev[j], curr[j - 1])

        prev = curr

    return prev[m]


# CODE:
if __name__ == "__main__":
    text1 = "abcde"
    text2 = "ace"

    print(lcs_memoization(text1, text2))
    print(lcs_tabulation(text1, text2))
    print(lcs_optimized(text1, text2))

    # Expected output:
    # 3
    # 3
    # 3


# TIME COMPLEXITY: O(n * m)
# SPACE COMPLEXITY:
# Memoization: O(n * m) + O(n + m) recursion stack
# Tabulation: O(n * m)
# Optimized: O(m)
