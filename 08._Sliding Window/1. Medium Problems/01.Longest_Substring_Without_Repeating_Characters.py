# QUESTION:
# Find the length of the longest substring without repeating
# characters.
#
# Example:
# Input:  "abcabcbb"
# Output: 3
#
# Explanation: "abc" is the longest substring without duplicates.
#
# APPROACH:
# 1. Maintain a sliding window with unique characters.
# 2. Use a dictionary to store the last seen index of each character.
# 3. If a character repeats inside the current window,
#    move the left pointer past its previous occurrence.
# 4. Update the maximum window length.


def length_of_longest_substring(s: str) -> int:
    last_seen = {}
    left = 0
    max_length = 0

    for right, char in enumerate(s):

        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1

        last_seen[char] = right

        max_length = max(max_length, right - left + 1)

    return max_length


# CODE:
# print(length_of_longest_substring("abcabcbb"))  # 3
# print(length_of_longest_substring("bbbbb"))  # 1
# print(length_of_longest_substring("pwwkew"))  # 3
# print(length_of_longest_substring(""))  # 0


# TIME COMPLEXITY = O(N)
# Each character is processed once.
#
# SPACE COMPLEXITY = O(M)
# M = number of distinct characters encountered.
