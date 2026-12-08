
# QUESTION:
# Find the minimum insertions required to make a string
# a palindrome.

# APPROACH:
# Minimum insertions = string length - LPS length.


def min_insertions_to_palindrome(s: str) -> int:
    n = len(s)

    if n <= 1:
        return 0

    reversed_s = s[::-1]
    prev = [0] * (n + 1)

    for i in range(1, n + 1):
        curr = [0] * (n + 1)

        for j in range(1, n + 1):
            if s[i - 1] == reversed_s[j - 1]:
                curr[j] = 1 + prev[j - 1]
            else:
                curr[j] = max(prev[j], curr[j - 1])

        prev = curr

    lps = prev[n]
    return n - lps


# CODE:
if __name__ == "__main__":
    s = "mbadm"

    print(min_insertions_to_palindrome(s))
    # Expected output: 2


# TIME COMPLEXITY: O(n^2)
# SPACE COMPLEXITY: O(n)
