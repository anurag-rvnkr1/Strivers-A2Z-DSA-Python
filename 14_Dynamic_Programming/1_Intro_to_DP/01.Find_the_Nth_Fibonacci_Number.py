
# QUESTION:
# Find the nth Fibonacci number.
#
# APPROACH:
# Implement four approaches:
# 1. Recursion
# 2. Memoization (Top-Down DP)
# 3. Tabulation (Bottom-Up DP)
# 4. Space Optimization


# APPROACH 1: RECURSION
def fibonacci_recursive(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")

    if n <= 1:
        return n

    return (
        fibonacci_recursive(n - 1)
        + fibonacci_recursive(n - 2)
    )


# TIME COMPLEXITY: O(2^n)
# SPACE COMPLEXITY: O(n) recursion stack


# APPROACH 2: MEMOIZATION
def fibonacci_memoization(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")

    dp = [-1] * (n + 1)

    def solve(num: int) -> int:
        if num <= 1:
            return num

        if dp[num] != -1:
            return dp[num]

        dp[num] = solve(num - 1) + solve(num - 2)
        return dp[num]

    return solve(n)


# TIME COMPLEXITY: O(n)
# SPACE COMPLEXITY: O(n) DP array + O(n) recursion stack


# APPROACH 3: TABULATION
def fibonacci_tabulation(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")

    if n <= 1:
        return n

    dp = [0] * (n + 1)

    dp[0] = 0
    dp[1] = 1

    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]


# TIME COMPLEXITY: O(n)
# SPACE COMPLEXITY: O(n) DP array


# APPROACH 4: SPACE OPTIMIZATION
def fibonacci_optimized(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")

    if n <= 1:
        return n

    prev2 = 0
    prev1 = 1

    for i in range(2, n + 1):
        current = prev1 + prev2
        prev2 = prev1
        prev1 = current

    return prev1


# TIME COMPLEXITY: O(n)
# SPACE COMPLEXITY: O(1)


# CODE:
if __name__ == "__main__":
    n = 7

    print("Recursive:", fibonacci_recursive(n))
    print("Memoization:", fibonacci_memoization(n))
    print("Tabulation:", fibonacci_tabulation(n))
    print("Optimized:", fibonacci_optimized(n))

    # Expected output:
    # Recursive: 13
    # Memoization: 13
    # Tabulation: 13
    # Optimized: 13
