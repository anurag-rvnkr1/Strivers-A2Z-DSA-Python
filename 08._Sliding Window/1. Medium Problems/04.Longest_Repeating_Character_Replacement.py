# QUESTION:
# Given an uppercase string s and integer k, replace at most
# k characters to obtain the longest substring containing
# the same character.
#
# Example:
# Input:  s = "ABAB", k = 2
# Output: 4
#
# APPROACH:
# 1. Maintain character frequencies inside the window.
# 2. Track the maximum frequency of any character in the window.
# 3. Required replacements =
#    window length - maximum character frequency.
# 4. If replacements exceed k, shrink the window.
# 5. Update the maximum valid window length.
#
# Note:
# max_frequency is intentionally not decreased when the window
# shrinks. This is a valid optimization for finding the maximum
# window length.


def character_replacement(s: str, k: int) -> int:
    if k < 0:
        raise ValueError("k cannot be negative")

    frequency = {}

    left = 0
    max_frequency = 0
    max_length = 0

    for right, char in enumerate(s):

        frequency[char] = frequency.get(char, 0) + 1

        max_frequency = max(
            max_frequency,
            frequency[char]
        )

        window_length = right - left + 1

        if window_length - max_frequency > k:
            frequency[s[left]] -= 1
            left += 1

        max_length = max(
            max_length,
            right - left + 1
        )

    return max_length


# CODE:
# print(character_replacement("ABAB", 2))  # 4
# print(character_replacement("AABABBA", 1))  # 4
# print(character_replacement("AAAA", 2))  # 4
# print(character_replacement("ABCDE", 1))  # 2


# TIME COMPLEXITY = O(N)
# Each character is processed once.
#
# SPACE COMPLEXITY = O(K_ALPHABET)
# At most the number of distinct characters in the string.
