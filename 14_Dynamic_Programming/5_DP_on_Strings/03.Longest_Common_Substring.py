
# QUESTION:
# Find the length of the Longest Common Substring.

# APPROACH:
# Consecutive matching characters extend a common suffix.
# A mismatch resets the current length to zero.


# TABULATION
def longest_common_substring_tabulation(
    s1: str,
    s2: str
) -> int:

    n, m = len(s1), len(s2)
    dp = [[0] * (m + 1) for _ in range(n + 1)]

    maximum = 0

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
                maximum = max(maximum, dp[i][j])
            else:
                dp[i][j] = 0

    return maximum


# SPACE OPTIMIZATION
def longest_common_substring_optimized(
    s1: str,
    s2: str
) -> int:

    n, m = len(s1), len(s2)
    prev = [0] * (m + 1)
    maximum = 0

    for i in range(1, n + 1):
        curr = [0] * (m + 1)

        for j in range(1, m + 1):
            if s1[i - 1] == s2[j - 1]:
                curr[j] = 1 + prev[j - 1]
                maximum = max(maximum, curr[j])

        prev = curr

    return maximum


# CODE:
if __name__ == "__main__":
    s1 = "ABCDGH"
    s2 = "ACDGHR"

    print(longest_common_substring_tabulation(s1, s2))
    print(longest_common_substring_optimized(s1, s2))

    # Expected output:
    # 4
    # 4


# TIME COMPLEXITY: O(n * m)
# SPACE COMPLEXITY:
# Tabulation: O(n * m)
# Optimized: O(m)
