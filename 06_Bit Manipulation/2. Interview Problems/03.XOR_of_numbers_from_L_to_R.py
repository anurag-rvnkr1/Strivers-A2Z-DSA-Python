# QUESTION:
# Given two integers L and R, calculate the XOR of
# every integer in the inclusive range [L, R].
#
# Example:
# Input: L = 4, R = 8
# Output: 8
#
# Explanation:
# 4 ^ 5 ^ 6 ^ 7 ^ 8 = 8
#
# APPROACH:
# Use the repeating pattern of XOR from 1 to N.
#
# XOR from 1 to N:
#   If N % 4 == 0: N
#   If N % 4 == 1: 1
#   If N % 4 == 2: N + 1
#   If N % 4 == 3: 0
#
# XOR(L to R) = XOR(1 to R) ^ XOR(1 to L-1)


def calculate_xor(n: int) -> int:
    if n < 0:
        return 0

    remainder = n % 4

    if remainder == 0:
        return n

    if remainder == 1:
        return 1

    if remainder == 2:
        return n + 1

    return 0


def find_xor(left: int, right: int) -> int:
    if left < 0 or right < left:
        raise ValueError("Require 0 <= L <= R")

    xor_left = calculate_xor(left - 1)
    xor_right = calculate_xor(right)

    return xor_left ^ xor_right


# CODE:
# print(find_xor(4, 8))    # 8
# print(find_xor(1, 4))    # 4
# print(find_xor(2, 5))    # 1
# print(find_xor(5, 5))    # 5
# print(find_xor(0, 3))    # 0


# TIME COMPLEXITY = O(1)
# Only a fixed number of arithmetic and bitwise operations.
#
# SPACE COMPLEXITY = O(1)
# No additional data structure is required.
