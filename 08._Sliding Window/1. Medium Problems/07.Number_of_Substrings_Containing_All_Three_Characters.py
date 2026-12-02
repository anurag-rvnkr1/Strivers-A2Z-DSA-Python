# QUESTION:
# Given a string containing only a, b, and c, count the number
# of substrings containing at least one occurrence of all
# three characters.
#
# Example:
# Input:  "abcabc"
# Output: 10
#
# APPROACH:
# 1. Maintain the last seen index of a, b, and c.
# 2. For each position, update the last seen index.
# 3. If all three characters have appeared, the number of
#    valid substrings ending at this position is:
#    min(last_a, last_b, last_c) + 1.
# 4. Add this number to the answer.


def number_of_substrings(s: str) -> int:
    last_seen = {
        'a': -1,
        'b': -1,
        'c': -1
    }

    count = 0

    for i, char in enumerate(s):
        if char not in last_seen:
            raise ValueError("String must contain only a, b and c")

        last_seen[char] = i

        count += min(last_seen.values()) + 1

    return count


# CODE:
# print(number_of_substrings("abcabc"))  # 10
# print(number_of_substrings("aaacb"))  # 3
# print(number_of_substrings("abc"))  # 1
# print(number_of_substrings("aaaa"))  # 0


# TIME COMPLEXITY = O(N)
# Each position is processed once; min() checks three values.
#
# SPACE COMPLEXITY = O(1)
# Only three last-seen indices are maintained.
