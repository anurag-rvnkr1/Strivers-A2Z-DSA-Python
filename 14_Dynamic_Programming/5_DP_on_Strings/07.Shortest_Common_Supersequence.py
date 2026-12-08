
# QUESTION:
# Find the shortest string containing both input strings
# as subsequences.

# APPROACH:
# 1. Build the LCS DP table.
# 2. Backtrack to construct the shortest supersequence.
# 3. Append remaining characters from either string.

def shortest_common_supersequence(
    str1: str,
    str2: str
) -> str:

    n, m = len(str1), len(str2)

    dp = [[0] * (m + 1) for _ in range(n + 1)]

    # Build LCS table.
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if str1[i - 1] == str2[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
            else:
                dp[i][j] = max(
                    dp[i - 1][j],
                    dp[i][j - 1]
                )

    # Reconstruct shortest common supersequence.
    i, j = n, m
    result = []

    while i > 0 and j > 0:
        if str1[i - 1] == str2[j - 1]:
            result.append(str1[i - 1])
            i -= 1
            j -= 1

        elif dp[i - 1][j] > dp[i][j - 1]:
            result.append(str1[i - 1])
            i -= 1

        else:
            result.append(str2[j - 1])
            j -= 1

    while i > 0:
        result.append(str1[i - 1])
        i -= 1

    while j > 0:
        result.append(str2[j - 1])
        j -= 1

    return "".join(reversed(result))


# CODE:
if __name__ == "__main__":
    str1 = "brute"
    str2 = "groot"

    answer = shortest_common_supersequence(str1, str2)

    print("SCS:", answer)
    print("Length:", len(answer))

    # One valid answer: "bgruteot"
    # Its length is 8.


# TIME COMPLEXITY: O(n * m)
# SPACE COMPLEXITY: O(n * m)
