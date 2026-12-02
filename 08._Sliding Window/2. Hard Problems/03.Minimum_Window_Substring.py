# QUESTION:
# Given two strings s and t, find the smallest substring
# of s containing all characters of t, including duplicates.
#
# Return an empty string if no valid window exists.
#
# Example:
# Input:
# s = "ADOBECODEBANC"
# t = "ABC"
#
# Output: "BANC"
#
# APPROACH:
# 1. Build a frequency dictionary for characters in t.
# 2. Maintain a sliding window over s.
# 3. Track how many required characters are still missing.
# 4. Expand the window by moving right.
# 5. Once all required characters are present:
#    - Update the minimum window.
#    - Shrink from the left as much as possible.
# 6. Return the smallest valid substring.
#
# Important:
# The missing counter tracks required character occurrences,
# so duplicate characters in t are handled correctly.


def min_window(s: str, t: str) -> str:
    if not s or not t or len(t) > len(s):
        return ""

    from collections import Counter

    required = Counter(t)
    missing = len(t)

    left = 0

    min_length = float("inf")
    min_start = 0

    for right, char in enumerate(s):

        if required[char] > 0:
            missing -= 1

        required[char] -= 1

        # A valid window has been found.
        while missing == 0:

            window_length = right - left + 1

            if window_length < min_length:
                min_length = window_length
                min_start = left

            left_char = s[left]
            required[left_char] += 1

            # Removing this character makes the window invalid.
            if required[left_char] > 0:
                missing += 1

            left += 1

    if min_length == float("inf"):
        return ""

    return s[min_start:min_start + min_length]


# CODE:
# print(min_window("ADOBECODEBANC", "ABC"))  # BANC
# print(min_window("a", "a"))  # a
# print(min_window("a", "aa"))  # ""
# print(min_window("aa", "aa"))  # aa
# print(min_window("ADOBECODEBANC", "AABC"))  # ADOBECODEBANC


# TIME COMPLEXITY = O(M + N)
# M = length of s, N = length of t.
# Each pointer moves forward at most M positions.
#
# SPACE COMPLEXITY = O(N + U)
# U = number of distinct characters in the source string
# that get added to the frequency counter.
