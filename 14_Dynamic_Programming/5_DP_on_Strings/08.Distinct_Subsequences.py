
# QUESTION:
# Count distinct subsequences of s equal to t.

# APPROACH:
# For a matching character:
# 1. Use it to match the current target character.
# 2. Skip it and search for another match.
#
# Empty target has exactly one matching subsequence: "".


# MEMOIZATION
def distinct_subsequences_memoization(
    s: str,
    t: str
) -> int:

    n, m = len(s), len(t)
    dp = [[None] * m for _ in range(n)]

    def solve(i: int, j: int) -> int:
        if j < 0:
            return 1

        if i < 0:
            return 0

        if dp[i][j] is not None:
            return dp[i][j]

        if s[i] == t[j]:
            dp[i][j] = (
                solve(i - 1, j - 1)
                + solve(i - 1, j)
            )
        else:
            dp[i][j] = solve(i - 1, j)

        return dp[i][j]

    return solve(n - 1, m - 1)


# TABULATION
def distinct_subsequences_tabulation(
    s: str,
    t: str
) -> int:

    n, m = len(s), len(t)
    dp = [[0] * (m + 1) for _ in range(n + 1)]

    # Empty target can be formed in exactly one way.
    for i in range(n + 1):
        dp[i][0] = 1

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            dp[i][j] = dp[i - 1][j]

            if s[i - 1] == t[j - 1]:
                dp[i][j] += dp[i - 1][j - 1]

    return dp[n][m]


# SPACE OPTIMIZATION
def distinct_subsequences_optimized(
    s: str,
    t: str
) -> int:

    m = len(t)
    dp = [0] * (m + 1)
    dp[0] = 1

    for char in s:
        # Descending iteration prevents reusing a source character.
        for j in range(m, 0, -1):
            if char == t[j - 1]:
                dp[j] += dp[j - 1]

    return dp[m]


# CODE:
if __name__ == "__main__":
    s = "rabbbit"
    t = "rabbit"

    print(distinct_subsequences_memoization(s, t))
    print(distinct_subsequences_tabulation(s, t))
    print(distinct_subsequences_optimized(s, t))

    # Expected output:
    # 3
    # 3
    # 3

    print(distinct_subsequences_optimized("babgbag", "bag"))
    # Expected output: 5


# TIME COMPLEXITY: O(n * m)
# SPACE COMPLEXITY:
# Memoization: O(n * m) + O(n + m) recursion stack
# Tabulation: O(n * m)
# Optimized: O(m)
#
# Python integers handle arbitrarily large counts.
