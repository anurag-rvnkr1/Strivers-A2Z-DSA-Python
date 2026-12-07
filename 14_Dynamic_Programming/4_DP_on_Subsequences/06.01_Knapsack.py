
# QUESTION:
# Maximize knapsack value without exceeding capacity W.
# Each item can be selected at most once.

# APPROACH:
# 1. Memoization
# 2. Tabulation
# 3. Space Optimization

from typing import List


# MEMOIZATION
def knapsack_memoization(
    weights: List[int],
    values: List[int],
    capacity: int
) -> int:

    n = len(weights)

    if n == 0 or capacity <= 0:
        return 0

    dp = [[None] * (capacity + 1) for _ in range(n)]

    def solve(i: int, remaining: int) -> int:
        if i == 0:
            return values[0] if weights[0] <= remaining else 0

        if dp[i][remaining] is not None:
            return dp[i][remaining]

        not_take = solve(i - 1, remaining)
        take = 0

        if weights[i] <= remaining:
            take = values[i] + solve(
                i - 1, remaining - weights[i]
            )

        dp[i][remaining] = max(take, not_take)
        return dp[i][remaining]

    return solve(n - 1, capacity)


# TABULATION
def knapsack_tabulation(
    weights: List[int],
    values: List[int],
    capacity: int
) -> int:

    n = len(weights)

    if n == 0 or capacity <= 0:
        return 0

    dp = [[0] * (capacity + 1) for _ in range(n)]

    for w in range(weights[0], capacity + 1):
        dp[0][w] = values[0]

    for i in range(1, n):
        for w in range(capacity + 1):
            not_take = dp[i - 1][w]
            take = 0

            if weights[i] <= w:
                take = values[i] + dp[i - 1][w - weights[i]]

            dp[i][w] = max(take, not_take)

    return dp[n - 1][capacity]


# SPACE OPTIMIZATION
def knapsack_optimized(
    weights: List[int],
    values: List[int],
    capacity: int
) -> int:

    if len(weights) != len(values):
        raise ValueError("weights and values must have equal length")

    dp = [0] * (capacity + 1)

    for weight, value in zip(weights, values):
        # Descending order prevents using an item more than once.
        for current in range(capacity, weight - 1, -1):
            dp[current] = max(
                dp[current],
                value + dp[current - weight]
            )

    return dp[capacity]


# CODE:
if __name__ == "__main__":
    weights = [4, 5, 1]
    values = [1, 2, 3]
    capacity = 4

    print(knapsack_memoization(weights, values, capacity))
    print(knapsack_tabulation(weights, values, capacity))
    print(knapsack_optimized(weights, values, capacity))

    # Expected output:
    # 3
    # 3
    # 3


# TIME COMPLEXITY: O(n * W)
# SPACE COMPLEXITY:
# Memoization: O(n * W) + O(n) recursion stack
# Tabulation: O(n * W)
# Optimized: O(W)
