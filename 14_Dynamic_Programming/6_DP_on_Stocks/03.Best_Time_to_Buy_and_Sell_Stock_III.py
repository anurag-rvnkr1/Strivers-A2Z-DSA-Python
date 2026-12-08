
# QUESTION:
# Maximize stock profit using at most 2 transactions.
# You must sell before buying again.

# APPROACH:
# 1. Memoization
# 2. Tabulation
# 3. Space Optimization
#
# State:
# can_buy = 1: allowed to buy
# can_buy = 0: currently holding stock
# transactions_left: remaining purchases allowed


# MEMOIZATION
def max_profit_memoization(prices: list[int]) -> int:
    n = len(prices)
    dp = [
        [[None] * 3 for _ in range(2)]
        for _ in range(n)
    ]

    def solve(day: int, can_buy: int, remaining: int) -> int:
        if day == n or remaining == 0:
            return 0

        if dp[day][can_buy][remaining] is not None:
            return dp[day][can_buy][remaining]

        if can_buy:
            buy = -prices[day] + solve(
                day + 1, 0, remaining - 1
            )
            skip = solve(day + 1, 1, remaining)
            answer = max(buy, skip)
        else:
            sell = prices[day] + solve(
                day + 1, 1, remaining
            )
            hold = solve(day + 1, 0, remaining)
            answer = max(sell, hold)

        dp[day][can_buy][remaining] = answer
        return answer

    return solve(0, 1, 2)


# TABULATION
def max_profit_tabulation(prices: list[int]) -> int:
    n = len(prices)
    dp = [
        [[0] * 3 for _ in range(2)]
        for _ in range(n + 1)
    ]

    for day in range(n - 1, -1, -1):
        for can_buy in range(2):
            for remaining in range(1, 3):
                if can_buy:
                    dp[day][can_buy][remaining] = max(
                        -prices[day]
                        + dp[day + 1][0][remaining - 1],
                        dp[day + 1][1][remaining]
                    )
                else:
                    dp[day][can_buy][remaining] = max(
                        prices[day]
                        + dp[day + 1][1][remaining],
                        dp[day + 1][0][remaining]
                    )

    return dp[0][1][2]


# SPACE OPTIMIZATION
def max_profit_optimized(prices: list[int]) -> int:
    ahead = [[0] * 3 for _ in range(2)]

    for price in reversed(prices):
        current = [[0] * 3 for _ in range(2)]

        for remaining in range(1, 3):
            current[1][remaining] = max(
                -price + ahead[0][remaining - 1],
                ahead[1][remaining]
            )

            current[0][remaining] = max(
                price + ahead[1][remaining],
                ahead[0][remaining]
            )

        ahead = current

    return ahead[1][2]


# CODE:
if __name__ == "__main__":
    prices = [3, 3, 5, 0, 0, 3, 1, 4]

    print(max_profit_memoization(prices))
    print(max_profit_tabulation(prices))
    print(max_profit_optimized(prices))

    # Expected output:
    # 6
    # 6
    # 6


# TIME COMPLEXITY: O(n * 2 * 2) = O(n)
# SPACE COMPLEXITY:
# Memoization: O(n) DP + O(n) recursion stack
# Tabulation: O(n)
# Optimized: O(1)
