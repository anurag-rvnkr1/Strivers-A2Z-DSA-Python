# QUESTION:
# Given a non-negative integer as a string and an integer k,
# remove exactly k digits to obtain the smallest possible number.
#
# Example:
# Input: num = "1432219", k = 3
# Output: "1219"
#
# APPROACH:
# 1. Use a monotonic increasing stack of digits.
# 2. For each digit, remove previous larger digits while k > 0.
# 3. Push the current digit.
# 4. If removals remain, remove digits from the end.
# 5. Strip leading zeros.
# 6. Return "0" if no digits remain.

def remove_k_digits(num: str, k: int) -> str:
    if k < 0 or k > len(num):
        raise ValueError("k must be between 0 and len(num)")

    stack = []

    for digit in num:
        while stack and k > 0 and stack[-1] > digit:
            stack.pop()
            k -= 1

        stack.append(digit)

    # Remove remaining digits from the right.
    if k > 0:
        stack = stack[:-k]

    result = "".join(stack).lstrip("0")

    return result if result else "0"

# CODE:
# print(remove_k_digits("1432219", 3))  # 1219
# print(remove_k_digits("10200", 1))  # 200
# print(remove_k_digits("10", 2))  # 0
# print(remove_k_digits("123456", 3))  # 123

# TIME COMPLEXITY = O(N)
# Each digit is pushed and popped at most once.
#
# SPACE COMPLEXITY = O(N)
# Stack stores the digits.
