
# QUESTION:
# Find the minimum number of coins needed to make amount.
# Each denomination can be used unlimited times.
# Return -1 if the amount cannot be formed.

# APPROACH:
# 1. Memoization
# 2. Tabulation
# 3. Space Optimization

from typing import List


# MEMOIZATION
def coin_change_memoization(
    coins: List[int],
    amount: int
) -> int:

    if amount < 0:
        return -1

    if any(coin <= 0 for coin in coins):
        raise ValueError("Coin denominations must be positive")

    n = len(coins)

    if amount == 0:
        return 0

    if n == 0:
        return -1

    dp = [[None] * (amount + 1) for _ in range(n)]
    INF = amount + 1

    def solve(i: int, remaining: int) -> int:
        if remaining == 0:
            return 0

        if i == 0:
            return (
                remaining // coins[0]
                if remaining % coins[0] == 0
                else INF
            )

        if dp[i][remaining] is not None:
            return dp[i][remaining]

        not_take = solve(i - 1, remaining)
        take = INF

        if coins[i] <= remaining:
            take = 1 + solve(i, remaining - coins[i])

        dp[i][remaining] = min(take, not_take)
        return dp[i][remaining]

    answer = solve(n - 1, amount)
    return -1 if answer >= INF else answer


# TABULATION
def coin_change_tabulation(
    coins: List[int],
    amount: int
) -> int:

    if amount < 0:
        return -1

    if any(coin <= 0 for coin in coins):
        raise ValueError("Coin denominations must be positive")

    if amount == 0:
        return 0

    if not coins:
        return -1

    n = len(coins)
    INF = amount + 1

    dp = [[INF] * (amount + 1) for _ in range(n)]

    for current in range(amount + 1):
        if current % coins[0] == 0:
            dp[0][current] = current // coins[0]

    for i in range(1, n):
        for current in range(amount + 1):
            not_take = dp[i - 1][current]
            take = INF

            if coins[i] <= current:
                take = 1 + dp[i][current - coins[i]]

            dp[i][current] = min(take, not_take)

    answer = dp[n - 1][amount]
    return -1 if answer >= INF else answer


# SPACE OPTIMIZATION
def coin_change_optimized(
    coins: List[int],
    amount: int
) -> int:

    if amount < 0:
        return -1

    if any(coin <= 0 for coin in coins):
        raise ValueError("Coin denominations must be positive")

    if amount == 0:
        return 0

    if not coins:
        return -1

    INF = amount + 1
    dp = [INF] * (amount + 1)
    dp[0] = 0

    for coin in coins:
        # Ascending order permits unlimited reuse of this coin.
        for current in range(coin, amount + 1):
            dp[current] = min(
                dp[current],
                1 + dp[current - coin]
            )

    return -1 if dp[amount] >= INF else dp[amount]


# CODE:
if __name__ == "__main__":
    coins = [1, 2, 5]
    amount = 11

    print(coin_change_memoization(coins, amount))
    print(coin_change_tabulation(coins, amount))
    print(coin_change_optimized(coins, amount))

    # Expected output:
    # 3
    # 3
    # 3


# TIME COMPLEXITY: O(n * amount)
# SPACE COMPLEXITY:
# Memoization: O(n * amount) + O(amount) recursion stack
# Tabulation: O(n * amount)
# Optimized: O(amount)
