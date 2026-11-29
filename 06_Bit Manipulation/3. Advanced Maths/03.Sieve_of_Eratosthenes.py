# QUESTION:
# Given an integer n, count the number of prime numbers
# strictly less than n.
#
# Example:
# Input: n = 10
# Output: 4
#
# Explanation:
# Prime numbers less than 10 are 2, 3, 5 and 7.
#
# APPROACH:
# 1. Create a boolean array initialized to True.
# 2. Mark 0 and 1 as non-prime.
# 3. Start iterating from 2.
# 4. If a number is prime, mark all its multiples
#    starting from its square as non-prime.
# 5. Count all remaining prime numbers.


def count_primes(n: int) -> int:
    if n <= 2:
        return 0

    is_prime = [True] * n
    is_prime[0] = False
    is_prime[1] = False

    i = 2

    while i * i < n:
        if is_prime[i]:
            for j in range(i * i, n, i):
                is_prime[j] = False

        i += 1

    return sum(is_prime)


# CODE:
# print(count_primes(10))   # 4
# print(count_primes(20))   # 8
# print(count_primes(1))    # 0
# print(count_primes(2))    # 0
# print(count_primes(100))  # 25


# TIME COMPLEXITY = O(N log log N)
# Standard Sieve of Eratosthenes complexity.
#
# SPACE COMPLEXITY = O(N)
# Boolean array of size N.
