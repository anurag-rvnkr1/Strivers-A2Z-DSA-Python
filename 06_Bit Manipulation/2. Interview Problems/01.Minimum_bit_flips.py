# QUESTION:
# Given two integers start and goal, find the minimum number
# of bit flips required to convert start into goal.
#
# Example:
# Input: start = 10, goal = 7
# Output: 3
#
# Explanation:
# 10 = 1010
#  7 = 0111
# Three bits are different.
#
# APPROACH:
# 1. XOR start and goal.
# 2. XOR produces 1 wherever the corresponding bits differ.
# 3. Count the set bits in the XOR result.
# 4. Return the count.


def min_bit_flips(start: int, goal: int) -> int:
    if start < 0 or goal < 0:
        raise ValueError("Inputs must be non-negative")

    xor_result = start ^ goal

    return xor_result.bit_count()


# CODE:
# print(min_bit_flips(10, 7))   # 3
# print(min_bit_flips(3, 4))    # 3
# print(min_bit_flips(0, 0))    # 0
# print(min_bit_flips(7, 7))    # 0
# print(min_bit_flips(15, 0))   # 4


# TIME COMPLEXITY = O(log(max(start, goal)))
# Count the set bits in the XOR result.
#
# SPACE COMPLEXITY = O(1)
# Only a constant amount of extra space is used.
