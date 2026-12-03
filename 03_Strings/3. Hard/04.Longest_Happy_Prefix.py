# QUESTION:
# A happy prefix is a non-empty prefix that is also a suffix,
# excluding the entire string itself.
#
# Return the longest happy prefix.
# Return an empty string if none exists.


# APPROACH:
# Use the KMP LPS array.
# The final LPS value gives the length of the longest
# proper prefix that is also a suffix.
#
# Return the prefix of that length.


def build_lps(s: str) -> list[int]:
    n = len(s)
    lps = [0] * n

    length = 0
    i = 1

    while i < n:
        if s[i] == s[length]:
            length += 1
            lps[i] = length
            i += 1

        elif length > 0:
            length = lps[length - 1]

        else:
            lps[i] = 0
            i += 1

    return lps


def longest_happy_prefix(s: str) -> str:
    if not s:
        return ""

    lps = build_lps(s)
    length = lps[-1]

    return s[:length]


# CODE:
# print(longest_happy_prefix("level"))       # "l"
# print(longest_happy_prefix("ababab"))      # "abab"
# print(longest_happy_prefix("leetcodeleet"))  # "leet"
# print(longest_happy_prefix("a"))           # ""
# print(longest_happy_prefix("abcdef"))      # ""

# TIME COMPLEXITY:
# O(N), LPS construction.

# SPACE COMPLEXITY:
# O(N), LPS array.
