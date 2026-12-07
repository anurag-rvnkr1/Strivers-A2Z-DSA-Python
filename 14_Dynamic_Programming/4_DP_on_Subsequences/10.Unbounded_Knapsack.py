
# QUESTION:
# Maximize profit with knapsack capacity W.
# Every item can be selected unlimited times.

# APPROACH:
# 1. Memoization
# 2. Tabulation
# 3. Space Optimization

from typing import List


# MEMOIZATION
def unbounded_knapsack_memoization(
    weights: List[int],
    values: List[int],
    capacity: int
) -> int:

    n = len(weights)

    if len(values) != n:
        raise ValueError("weights and values must have equal length")

    if capacity < 0:
        raise ValueError("capacity must be non-negative")

    if any(weight <= 0 for weight in weights):
        raise ValueError("Item weights must be positive")

    if n == 0 or capacity == 0:
        return 0

    dp = [[None] * (capacity + 1) for _ in range(n)]

    def solve(i: int, remaining: int) -> int:
        if i == 0:
            return (remaining // weights[0]) * values[0]

        if dp[i][remaining] is not None:
            return dp[i][remaining]

        not_take = solve(i - 1, remaining)
        take = float("-inf")

        if weights[i] <= remaining:
            take = values[i] + solve(
                i, remaining - weights[i]
            )

        dp[i][remaining] = max(take, not_take)
        return dp[i][remaining]

    return solve(n - 1, capacity)


# TABULATION
def unbounded_knapsack_tabulation(
    weights: List[int],
    values: List[int],
    capacity: int
) -> int:

    n = len(weights)

    if len(values) != n:
        raise ValueError("weights and values must have equal length")

    if capacity < 0:
        raise ValueError("capacity must be non-negative")

    if any(weight <= 0 for weight in weights):
        raise ValueError("Item weights must be positive")

    if n == 0 or capacity == 0:
        return 0

    dp = [[0] * (capacity + 1) for _ in range(n)]

    for current in range(capacity + 1):
        dp[0][current] = (
            current // weights[0]
        ) * values[0]

    for i in range(1, n):
        for current in range(capacity + 1):
            not_take = dp[i - 1][current]
            take = float("-inf")

            if weights[i] <= current:
                take = (
                    values[i] + dp[i][current - weights[i]]
                )

            dp[i][current] = max(take, not_take)

    return dp[n - 1][capacity]


# SPACE OPTIMIZATION
def unbounded_knapsack_optimized(
    weights: List[int],
    values: List[int],
    capacity: int
) -> int:

    n = len(weights)

    if len(values) != n:
        raise ValueError("weights and values must have equal length")

    if capacity < 0:
        raise ValueError("capacity must be non-negative")

    if any(weight <= 0 for weight in weights):
        raise ValueError("Item weights must be positive")

    dp = [0] * (capacity + 1)

    for weight, value in zip(weights, values):
        # Ascending order allows the same item to be reused.
        for current in range(weight, capacity + 1):
            dp[current] = max(
                dp[current],
                value + dp[current - weight]
            )

    return dp[capacity]


# CODE:
if __name__ == "__main__":
    weights = [2, 1]
    values = [1, 1]
    capacity = 3

    print(unbounded_knapsack_memoization(weights, values, capacity))
    print(unbounded_knapsack_tabulation(weights, values, capacity))
    print(unbounded_knapsack_optimized(weights, values, capacity))

    # Expected output:
    # 3
    # 3
    # 3


# TIME COMPLEXITY: O(n * W)
# SPACE COMPLEXITY:
# Memoization: O(n * W) + O(W) recursion stack
# Tabulation: O(n * W)
# Optimized: O(W)
