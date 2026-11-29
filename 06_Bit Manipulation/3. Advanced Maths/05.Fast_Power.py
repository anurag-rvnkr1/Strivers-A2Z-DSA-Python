# QUESTION:
# Implement pow(x, n), which calculates x raised to
# the power n.
#
# Examples:
# Input: x = 2.0, n = 10
# Output: 1024.0
#
# Input: x = 2.0, n = -2
# Output: 0.25
#
# APPROACH:
# Use binary exponentiation.
#
# 1. Initialize result = 1.
# 2. If n is negative, take the reciprocal of x
#    and make n positive.
# 3. If n is odd, multiply result by x.
# 4. Square x.
# 5. Divide n by 2 using right shift.
# 6. Continue until n becomes zero.


def my_pow(x: float, n: int) -> float:
    if n == 0:
        return 1.0

    if x == 0:
        if n < 0:
            raise ZeroDivisionError("Zero cannot be raised to a negative power")
        return 0.0

    if n < 0:
        x = 1 / x
        n = -n

    result = 1.0

    while n > 0:
        if n & 1:
            result *= x

        x *= x
        n >>= 1

    return result


# CODE:
# print(my_pow(2.0, 10))    # 1024.0
# print(my_pow(2.0, -2))    # 0.25
# print(my_pow(3.0, 3))     # 27.0
# print(my_pow(5.0, 0))     # 1.0
# print(my_pow(2.0, 31))    # 2147483648.0


# TIME COMPLEXITY = O(log N)
# Exponent is divided by 2 in every iteration.
#
# SPACE COMPLEXITY = O(1)
# Only a constant number of variables are used.
