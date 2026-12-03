# QUESTION:
# Given a string containing '(', ')' and '*', determine
# whether it is valid.
#
# Rules:
# '(' must have a matching ')'.
# ')' must have a preceding matching '('.
# '*' can represent:
#   1. An opening parenthesis '('
#   2. A closing parenthesis ')'
#   3. An empty string
#
# Example:
# Input:  "(*))"
# Output: True
#
# APPROACH:
# Maintain two variables:
# low  = minimum possible number of unmatched opening brackets.
# high = maximum possible number of unmatched opening brackets.
#
# For '(':
#   Increase both low and high.
#
# For ')':
#   Decrease high.
#   Decrease low, but never below zero.
#
# For '*':
#   Decrease low (treat it as ')').
#   Increase high (treat it as '(').
#
# If high becomes negative, no valid interpretation exists.
# At the end, low must be zero.


def check_valid_string(s: str) -> bool:
    low = 0
    high = 0

    for char in s:

        if char == '(':
            low += 1
            high += 1

        elif char == ')':
            low = max(0, low - 1)
            high -= 1

        elif char == '*':
            low = max(0, low - 1)
            high += 1

        else:
            raise ValueError("Invalid character in input")

        if high < 0:
            return False

    return low == 0


# CODE:
# print(check_valid_string("(*))"))  # True
# print(check_valid_string("(*)"))  # True
# print(check_valid_string("(*)))"))  # False
# print(check_valid_string("((*)"))  # True
# print(check_valid_string(")("))  # False
# print(check_valid_string(""))  # True


# TIME COMPLEXITY = O(N)
# Each character is processed once.
#
# SPACE COMPLEXITY = O(1)
# Only two counters are maintained.
