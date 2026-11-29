# QUESTION:
# Given an integer N, find all its divisors in ascending order.
#
# Example:
# Input: N = 20
# Output: [1, 2, 4, 5, 10, 20]
#
# APPROACH:
# 1. Iterate from 1 to sqrt(N).
# 2. If i divides N, add i to the smaller divisors.
# 3. Add N // i to the larger divisors if it is different from i.
# 4. Reverse the larger divisors.
# 5. Combine both lists to get ascending order.


def print_divisors(n: int) -> list[int]:
    if n <= 0:
        raise ValueError("N must be a positive integer")

    smaller = []
    larger = []

    i = 1

    while i * i <= n:
        if n % i == 0:
            smaller.append(i)

            if i != n // i:
                larger.append(n // i)

        i += 1

    return smaller + larger[::-1]


# CODE:
# print(print_divisors(20))
# Output: [1, 2, 4, 5, 10, 20]
#
# print(print_divisors(36))
# Output: [1, 2, 3, 4, 6, 9, 12, 18, 36]
#
# print(print_divisors(7))
# Output: [1, 7]


# TIME COMPLEXITY = O(sqrt(N))
# SPACE COMPLEXITY = O(sqrt(N))
# Stores all divisors.
