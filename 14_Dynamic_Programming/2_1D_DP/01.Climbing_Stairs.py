
# QUESTION:
# Find the number of distinct ways to climb n stairs.
# Each time, you can climb either 1 or 2 steps.

# APPROACH:
# 1. Recursion
# 2. Memoization
# 3. Tabulation
# 4. Space Optimization


# RECURSION
def climb_recursive(n: int) -> int:
    if n < 0:
        return 0

    if n <= 1:
        return 1

    return climb_recursive(n - 1) + climb_recursive(n - 2)


# MEMOIZATION
def climb_memoization(n: int) -> int:
    if n < 0:
        return 0

    dp = [-1] * (n + 1)

    def solve(i: int) -> int:
        if i <= 1:
            return 1

        if dp[i] != -1:
            return dp[i]

        dp[i] = solve(i - 1) + solve(i - 2)
        return dp[i]

    return solve(n)


# TABULATION
def climb_tabulation(n: int) -> int:
    if n < 0:
        return 0

    if n <= 1:
        return 1

    dp = [0] * (n + 1)
    dp[0] = 1
    dp[1] = 1

    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]


# SPACE OPTIMIZATION
def climb_optimized(n: int) -> int:
    if n < 0:
        return 0

    if n <= 1:
        return 1

    prev2 = 1
    prev1 = 1

    for i in range(2, n + 1):
        current = prev1 + prev2
        prev2 = prev1
        prev1 = current

    return prev1


# CODE:
if __name__ == "__main__":
    n = 5

    print("Recursion:", climb_recursive(n))
    print("Memoization:", climb_memoization(n))
    print("Tabulation:", climb_tabulation(n))
    print("Optimized:", climb_optimized(n))

    # Expected output:
    # Recursion: 8
    # Memoization: 8
    # Tabulation: 8
    # Optimized: 8


# TIME COMPLEXITY:
# Recursion: O(2^n)
# Memoization: O(n)
# Tabulation: O(n)
# Optimized: O(n)
#
# SPACE COMPLEXITY:
# Recursion: O(n) recursion stack
# Memoization: O(n) DP array + recursion stack
# Tabulation: O(n)
# Optimized: O(1)
