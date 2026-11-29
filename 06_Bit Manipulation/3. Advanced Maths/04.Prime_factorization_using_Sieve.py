# QUESTION:
# Given a positive integer N, find its prime factorization.
# Return prime factors including repeated occurrences.
#
# Example:
# Input: N = 12246
# Output: [2, 3, 13, 157]
#
# Explanation:
# 12246 = 2 * 3 * 13 * 157
#
# APPROACH:
# 1. Build a smallest prime factor (SPF) array.
# 2. For every number, store its smallest prime divisor.
# 3. Repeatedly divide N by its smallest prime factor.
# 4. Append each factor to the result.
# 5. Stop when N becomes 1.


def smallest_prime_factor_sieve(n: int) -> list[int]:
    spf = list(range(n + 1))

    for i in range(2, int(n ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, n + 1, i):
                if spf[j] == j:
                    spf[j] = i

    return spf


def find_prime_factors(n: int) -> list[int]:
    if n < 1:
        raise ValueError("N must be a positive integer")

    spf = smallest_prime_factor_sieve(n)
    factors = []

    while n > 1:
        prime = spf[n]
        factors.append(prime)
        n //= prime

    return factors


# CODE:
# print(find_prime_factors(12246))
# Output: [2, 3, 13, 157]
#
# print(find_prime_factors(100))
# Output: [2, 2, 5, 5]
#
# print(find_prime_factors(17))
# Output: [17]
#
# print(find_prime_factors(1))
# Output: []


# TIME COMPLEXITY = O(N log log N + log N)
# Sieve preprocessing takes O(N log log N).
# Factor extraction takes O(log N) iterations.
#
# SPACE COMPLEXITY = O(N)
# Stores the smallest prime factor array.
