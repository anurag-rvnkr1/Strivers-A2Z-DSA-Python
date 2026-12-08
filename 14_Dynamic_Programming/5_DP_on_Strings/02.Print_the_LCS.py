
# QUESTION:
# Reconstruct and return the Longest Common Subsequence
# of two strings.

# APPROACH:
# 1. Build the LCS DP table.
# 2. Backtrack through the table.
# 3. Reverse the collected characters.


def print_lcs(s1: str, s2: str) -> str:
    n, m = len(s1), len(s2)

    dp = [[0] * (m + 1) for _ in range(n + 1)]

    # Build LCS table.
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
            else:
                dp[i][j] = max(
                    dp[i - 1][j],
                    dp[i][j - 1]
                )

    # Reconstruct LCS.
    i, j = n, m
    result = []

    while i > 0 and j > 0:
        if s1[i - 1] == s2[j - 1]:
            result.append(s1[i - 1])
            i -= 1
            j -= 1

        elif dp[i - 1][j] > dp[i][j - 1]:
            i -= 1

        else:
            j -= 1

    return "".join(reversed(result))


# CODE:
if __name__ == "__main__":
    s1 = "abcde"
    s2 = "ace"

    answer = print_lcs(s1, s2)

    print("LCS:", answer)
    print("Length:", len(answer))

    # Expected output:
    # LCS: ace
    # Length: 3


# TIME COMPLEXITY: O(n * m)
# SPACE COMPLEXITY: O(n * m)
