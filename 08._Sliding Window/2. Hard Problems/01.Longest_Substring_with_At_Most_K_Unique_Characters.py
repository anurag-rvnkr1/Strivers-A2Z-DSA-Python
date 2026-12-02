# QUESTION:
# Given a string s and an integer k, find the length of the
# longest substring containing at most k distinct characters.
#
# Example:
# Input:  s = "abbbbbbc", k = 2
# Output: 7
#
# APPROACH:
# 1. Use a variable-size sliding window.
# 2. Maintain character frequencies using a dictionary.
# 3. Expand the window by moving right.
# 4. If distinct characters exceed k, shrink from the left.
# 5. Update the maximum valid window length.


def k_distinct_chars(k: int, s: str) -> int:
    if k <= 0:
        return 0

    frequency = {}

    left = 0
    max_length = 0

    for right, char in enumerate(s):

        frequency[char] = frequency.get(char, 0) + 1

        while len(frequency) > k:
            left_char = s[left]

            frequency[left_char] -= 1

            if frequency[left_char] == 0:
                del frequency[left_char]

            left += 1

        max_length = max(
            max_length,
            right - left + 1
        )

    return max_length


# CODE:
# print(k_distinct_chars(2, "abbbbbbc"))  # 7
# print(k_distinct_chars(2, "abcbbbbcccbdddadacb"))  # 10
# print(k_distinct_chars(1, "aaaa"))  # 4
# print(k_distinct_chars(0, "abc"))  # 0


# TIME COMPLEXITY = O(N)
# Each character enters and leaves the window at most once.
#
# SPACE COMPLEXITY = O(K)
# At most k distinct characters are maintained.
