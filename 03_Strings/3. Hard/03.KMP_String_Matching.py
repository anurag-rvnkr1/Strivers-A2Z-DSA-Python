# QUESTION:
# Given a haystack and a needle, return the index of the
# first occurrence of needle in haystack.
# Return -1 if needle is not found.
#
# If needle is empty, return 0.


# APPROACH:
# KMP (Knuth-Morris-Pratt) avoids rechecking characters.
#
# Step 1: Build the LPS array for the pattern.
# LPS = Longest Proper Prefix which is also a Suffix.
#
# Step 2: Search the pattern in the text.
# On mismatch, use the LPS value to shift the pattern
# without moving the text pointer backwards.


def build_lps(pattern: str) -> list[int]:
    m = len(pattern)
    lps = [0] * m

    length = 0
    i = 1

    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1

        elif length > 0:
            length = lps[length - 1]

        else:
            lps[i] = 0
            i += 1

    return lps


def kmp_search(haystack: str, needle: str) -> int:
    if needle == "":
        return 0

    n = len(haystack)
    m = len(needle)

    lps = build_lps(needle)

    i = 0  # Text pointer
    j = 0  # Pattern pointer

    while i < n:
        if haystack[i] == needle[j]:
            i += 1
            j += 1

            if j == m:
                return i - j

        elif j > 0:
            j = lps[j - 1]

        else:
            i += 1

    return -1


# CODE:
# print(kmp_search("sadbutsad", "sad"))  # 0
# print(kmp_search("leetcode", "leeto"))  # -1
# print(kmp_search("aaaaa", "bba"))       # -1
# print(kmp_search("hello", "ll"))        # 2
# print(kmp_search("abc", ""))            # 0
#
# print(build_lps("ababaca"))
# [0, 0, 1, 2, 3, 0, 1]

# TIME COMPLEXITY:
# LPS construction: O(M)
# Pattern matching: O(N)
# Total: O(N + M)

# SPACE COMPLEXITY:
# O(M) for the LPS array.
