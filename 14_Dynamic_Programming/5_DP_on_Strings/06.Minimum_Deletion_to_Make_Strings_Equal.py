
# QUESTION:
# Find the minimum deletions needed to make two strings equal.
#
# APPROACH:
# Keep the LCS in both strings.
# Delete every character that is not part of the LCS.


def min_deletions_to_equal(
    word1: str,
    word2: str
) -> int:

    n, m = len(word1), len(word2)
    prev = [0] * (m + 1)

    for i in range(1, n + 1):
        curr = [0] * (m + 1)

        for j in range(1, m + 1):
            if word1[i - 1] == word2[j - 1]:
                curr[j] = 1 + prev[j - 1]
            else:
                curr[j] = max(prev[j], curr[j - 1])

        prev = curr

    lcs = prev[m]

    return n + m - 2 * lcs


# CODE:
if __name__ == "__main__":
    word1 = "sea"
    word2 = "eat"

    print(min_deletions_to_equal(word1, word2))
    # Expected output: 2


# TIME COMPLEXITY: O(n * m)
# SPACE COMPLEXITY: O(m)
