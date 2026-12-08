
# QUESTION:
# Implement wildcard pattern matching.
#
# '?' matches exactly one character.
# '*' matches any sequence, including an empty sequence.
# The entire input string must match the pattern.

# APPROACH:
# 1. Memoization
# 2. Tabulation
# 3. Space Optimization


# MEMOIZATION
def wildcard_memoization(s: str, p: str) -> bool:
    n, m = len(s), len(p)
    dp = [[None] * m for _ in range(n)]

    def solve(i: int, j: int) -> bool:
        # Both strings have been fully matched.
        if i < 0 and j < 0:
            return True

        # Pattern exhausted but input remains.
        if j < 0:
            return False

        # Input exhausted: remaining pattern must be all '*'.
        if i < 0:
            return all(char == "*" for char in p[:j + 1])

        if dp[i][j] is not None:
            return dp[i][j]

        if p[j] == s[i] or p[j] == "?":
            dp[i][j] = solve(i - 1, j - 1)

        elif p[j] == "*":
            # '*' matches zero chars OR consumes one char.
            dp[i][j] = (
                solve(i, j - 1)
                or solve(i - 1, j)
            )

        else:
            dp[i][j] = False

        return dp[i][j]

    return solve(n - 1, m - 1)


# TABULATION
def wildcard_tabulation(s: str, p: str) -> bool:
    n, m = len(s), len(p)

    dp = [[False] * (m + 1) for _ in range(n + 1)]
    dp[0][0] = True

    # Empty input matches only a prefix made entirely of '*'.
    for j in range(1, m + 1):
        dp[0][j] = dp[0][j - 1] and p[j - 1] == "*"

    for i in range(1, n + 1):
        for j in range(1, m + 1):

            if p[j - 1] == s[i - 1] or p[j - 1] == "?":
                dp[i][j] = dp[i - 1][j - 1]

            elif p[j - 1] == "*":
                dp[i][j] = (
                    dp[i][j - 1] or dp[i - 1][j]
                )

            else:
                dp[i][j] = False

    return dp[n][m]


# SPACE OPTIMIZATION
def wildcard_optimized(s: str, p: str) -> bool:
    n, m = len(s), len(p)

    prev = [False] * (m + 1)
    prev[0] = True

    for j in range(1, m + 1):
        prev[j] = prev[j - 1] and p[j - 1] == "*"

    for i in range(1, n + 1):
        curr = [False] * (m + 1)

        for j in range(1, m + 1):
            if p[j - 1] == s[i - 1] or p[j - 1] == "?":
                curr[j] = prev[j - 1]

            elif p[j - 1] == "*":
                curr[j] = curr[j - 1] or prev[j]

        prev = curr

    return prev[m]


# CODE:
if __name__ == "__main__":
    test_cases = [
        ("aa", "a", False),
        ("aa", "*", True),
        ("cb", "?a", False),
        ("adceb", "*a*b", True),
        ("acdcb", "a*c?b", False),
        ("", "***", True),
        ("", "?*", False)
    ]

    for s, p, expected in test_cases:
        result = wildcard_optimized(s, p)
        print(
            f"s={s!r}, p={p!r}, "
            f"result={result}, expected={expected}"
        )


# TIME COMPLEXITY: O(n * m)
# SPACE COMPLEXITY:
# Memoization: O(n * m) + O(n + m) recursion stack
# Tabulation: O(n * m)
# Optimized: O(m)
