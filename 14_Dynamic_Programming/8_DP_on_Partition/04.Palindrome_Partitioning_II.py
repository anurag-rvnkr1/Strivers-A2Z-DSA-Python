
# QUESTION:
# Find the minimum cuts needed to partition a string
# into palindromic substrings.

# APPROACH:
# 1. Precompute palindrome substrings.
# 2. Use DP to find minimum palindrome pieces.
# 3. Return the number of pieces minus one.


def min_cut_palindrome(s: str) -> int:
    n = len(s)

    if n <= 1:
        return 0

    # is_palindrome[i][j] indicates whether s[i:j+1]
    # is a palindrome.
    is_palindrome = [
        [False] * n for _ in range(n)
    ]

    # Build palindrome table.
    for i in range(n - 1, -1, -1):
        for j in range(i, n):
            if s[i] == s[j]:
                if j - i <= 2:
                    is_palindrome[i][j] = True
                else:
                    is_palindrome[i][j] = (
                        is_palindrome[i + 1][j - 1]
                    )

    # dp[i] = minimum number of palindrome pieces
    # required to partition s[i:].
    dp = [float("inf")] * (n + 1)
    dp[n] = 0

    for i in range(n - 1, -1, -1):
        for j in range(i, n):
            if is_palindrome[i][j]:
                dp[i] = min(
                    dp[i],
                    1 + dp[j + 1]
                )

    return dp[0] - 1


# CODE:
if __name__ == "__main__":
    test_cases = [
        ("aab", 1),
        ("a", 0),
        ("ab", 1),
        ("aabaa", 0),
        ("ababbbabbababa", 3)
    ]

    for s, expected in test_cases:
        result = min_cut_palindrome(s)
        print(
            f"{s!r}: {result}, expected: {expected}"
        )


# TIME COMPLEXITY: O(n^2)
# SPACE COMPLEXITY: O(n^2)
