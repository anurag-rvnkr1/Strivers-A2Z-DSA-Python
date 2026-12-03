# QUESTION:
# Given a string s, add characters only to the front
# to make it a palindrome.
# Return the shortest possible palindrome.


# APPROACH:
# We need to find the longest palindromic prefix of s.
#
# Reverse the string.
# Build the LPS array for:
# s + separator + reverse(s)
#
# The final LPS value gives the longest palindromic
# prefix length.
#
# Add the reverse of the remaining suffix to the front.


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


def shortest_palindrome(s: str) -> str:
    if len(s) <= 1:
        return s

    reversed_s = s[::-1]

    # Use an object separator so it cannot match
    # any character in the input string.
    combined = list(s) + [None] + list(reversed_s)

    n = len(combined)
    lps = [0] * n

    length = 0
    i = 1

    while i < n:
        if combined[i] == combined[length]:
            length += 1
            lps[i] = length
            i += 1

        elif length > 0:
            length = lps[length - 1]

        else:
            lps[i] = 0
            i += 1

    longest_palindromic_prefix = lps[-1]

    suffix_to_add = s[longest_palindromic_prefix:]
    return suffix_to_add[::-1] + s


# CODE:
# print(shortest_palindrome("aacecaaa"))  # "aaacecaaa"
# print(shortest_palindrome("abcd"))      # "dcbabcd"
# print(shortest_palindrome("a"))         # "a"
# print(shortest_palindrome(""))          # ""
# print(shortest_palindrome("aba"))       # "aba"
# print(shortest_palindrome("abb"))       # "bbabb"

# TIME COMPLEXITY:
# O(N), LPS construction and string processing.

# SPACE COMPLEXITY:
# O(N), combined sequence and LPS array.
