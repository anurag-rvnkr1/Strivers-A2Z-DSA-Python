
# QUESTION:
# Count combinations that make up amount using unlimited coins.
#
# APPROACH:
# Each denomination can be used unlimited times.
# Count combinations, not permutations.

from typing import List


# MEMOIZATION
def coin_change_2_memoization(
    coins: List[int],
    amount: int
) -> int:

    if amount < 0:
        return 0

    if any(coin <= 0 for coin in coins):
        raise ValueError("Coin denominations must be positive")

    n = len(coins)

    if amount == 0:
        return 1

    if n == 0:
        return 0

    dp = [[None] * (amount + 1) for _ in range(n)]

    def solve(i: int, remaining: int) -> int:
        if remaining == 0:
            return 1

        if i == 0:
            return int(remaining % coins[0] == 0)

        if dp[i][remaining] is not None:
            return dp[i][remaining]

        not_take = solve(i - 1, remaining)
        take = 0

        if coins[i] <= remaining:
            take = solve(i, remaining - coins[i])

        dp[i][remaining] = take + not_take
        return dp[i][remaining]

    return solve(n - 1, amount)


# TABULATION
def coin_change_2_tabulation(
    coins: List[int],
    amount: int
) -> int:

    if amount < 0:
        return 0

    if any(coin <= 0 for coin in coins):
        raise ValueError("Coin denominations must be positive")

    if amount == 0:
        return 1

    if not coins:
        return 0

    n = len(coins)
    dp = [[0] * (amount + 1) for _ in range(n)]

    for current in range(amount + 1):
        dp[0][current] = int(current % coins[0] == 0)

    for i in range(1, n):
        for current in range(amount + 1):
            not_take = dp[i - 1][current]
            take = (
                dp[i][current - coins[i]]
                if coins[i] <= current
                else 0
            )

            dp[i][current] = take + not_take

    return dp[n - 1][amount]


# SPACE OPTIMIZATION
def coin_change_2_optimized(
    coins: List[int],
    amount: int
) -> int:

    if amount < 0:
        return 0

    if any(coin <= 0 for coin in coins):
        raise ValueError("Coin denominations must be positive")

    dp = [0] * (amount + 1)
    dp[0] = 1

    for coin in coins:
        # Ascending order allows unlimited reuse.
        for current in range(coin, amount + 1):
            dp[current] += dp[current - coin]

    return dp[amount]


# CODE:
if __name__ == "__main__":
    coins = [1, 2, 5]
    amount = 5

    print(coin_change_2_memoization(coins, amount))
    print(coin_change_2_tabulation(coins, amount))
    print(coin_change_2_optimized(coins, amount))

    # Expected output:
    # 4
    # 4
    # 4


# TIME COMPLEXITY: O(n * amount)
# SPACE COMPLEXITY:
# Memoization: O(n * amount) + O(amount) recursion stack
# Tabulation: O(n * amount)
# Optimized: O(amount)
