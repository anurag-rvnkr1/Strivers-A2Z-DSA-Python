
# QUESTION:
# Find the length of the Longest Palindromic Subsequence.

# APPROACH:
# Calculate LCS between the string and its reverse.


def longest_palindromic_subsequence(s: str) -> int:
    reversed_s = s[::-1]
    n = len(s)

    prev = [0] * (n + 1)

    for i in range(1, n + 1):
        curr = [0] * (n + 1)

        for j in range(1, n + 1):
            if s[i - 1] == reversed_s[j - 1]:
                curr[j] = 1 + prev[j - 1]
            else:
                curr[j] = max(prev[j], curr[j - 1])

        prev = curr

    return prev[n]


# CODE:
if __name__ == "__main__":
    s = "bbbab"

    print(longest_palindromic_subsequence(s))
    # Expected output: 4


# TIME COMPLEXITY: O(n^2)
# SPACE COMPLEXITY: O(n)

