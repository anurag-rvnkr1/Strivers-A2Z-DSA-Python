# QUESTION:
# Given a number N, find its unique prime factors
# in increasing order.
#
# Example:
# Input: N = 100
# Output: [2, 5]
#
# Explanation:
# 100 = 2 * 2 * 5 * 5
# Unique prime factors are 2 and 5.
#
# APPROACH:
# 1. Iterate from 2 to sqrt(N).
# 2. If i divides N, add i to the answer.
# 3. Divide N repeatedly by i to remove its multiples.
# 4. If N remains greater than 1, it is another prime factor.
# 5. Return the factors in increasing order.


def all_prime_factors(n: int) -> list[int]:
    if n < 2:
        return []

    factors = []
    i = 2

    while i * i <= n:
        if n % i == 0:
            factors.append(i)

            while n % i == 0:
                n //= i

        i += 1

    if n > 1:
        factors.append(n)

    return factors


# CODE:
# print(all_prime_factors(100))  # [2, 5]
# print(all_prime_factors(12246))  # [2, 3, 13, 157]
# print(all_prime_factors(13))   # [13]
# print(all_prime_factors(1))    # []


# TIME COMPLEXITY = O(sqrt(N))
# Trial division up to the square root of N.
#
# SPACE COMPLEXITY = O(1) auxiliary space.
# Output storage is O(K), where K is the number of
# distinct prime factors.
