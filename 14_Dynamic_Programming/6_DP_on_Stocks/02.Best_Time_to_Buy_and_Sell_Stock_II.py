
# QUESTION:
# Maximize profit with unlimited buy/sell transactions.
# You can hold at most one share at any time.

# APPROACH:
# 1. Memoization
# 2. Tabulation
# 3. Space Optimization
# 4. Greedy


# MEMOIZATION
def max_profit_memoization(prices: list[int]) -> int:
    n = len(prices)
    dp = [[None] * 2 for _ in range(n)]

    def solve(day: int, can_buy: int) -> int:
        if day == n:
            return 0

        if dp[day][can_buy] is not None:
            return dp[day][can_buy]

        if can_buy:
            buy = -prices[day] + solve(day + 1, 0)
            skip = solve(day + 1, 1)
            dp[day][can_buy] = max(buy, skip)
        else:
            sell = prices[day] + solve(day + 1, 1)
            hold = solve(day + 1, 0)
            dp[day][can_buy] = max(sell, hold)

        return dp[day][can_buy]

    return solve(0, 1)


# TABULATION
def max_profit_tabulation(prices: list[int]) -> int:
    n = len(prices)
    dp = [[0] * 2 for _ in range(n + 1)]

    for day in range(n - 1, -1, -1):
        for can_buy in range(2):
            if can_buy:
                dp[day][can_buy] = max(
                    -prices[day] + dp[day + 1][0],
                    dp[day + 1][1]
                )
            else:
                dp[day][can_buy] = max(
                    prices[day] + dp[day + 1][1],
                    dp[day + 1][0]
                )

    return dp[0][1]


# SPACE OPTIMIZATION
def max_profit_optimized(prices: list[int]) -> int:
    ahead_buy = 0
    ahead_hold = 0

    for price in reversed(prices):
        current_buy = max(
            -price + ahead_hold,
            ahead_buy
        )

        current_hold = max(
            price + ahead_buy,
            ahead_hold
        )

        ahead_buy = current_buy
        ahead_hold = current_hold

    return ahead_buy


# GREEDY
def max_profit_greedy(prices: list[int]) -> int:
    profit = 0

    for i in range(1, len(prices)):
        profit += max(0, prices[i] - prices[i - 1])

    return profit


# CODE:
if __name__ == "__main__":
    prices = [7, 1, 5, 3, 6, 4]

    print(max_profit_memoization(prices))
    print(max_profit_tabulation(prices))
    print(max_profit_optimized(prices))
    print(max_profit_greedy(prices))

    # Expected output:
    # 7
    # 7
    # 7
    # 7


# TIME COMPLEXITY:
# All approaches: O(n)
#
# SPACE COMPLEXITY:
# Memoization: O(n) DP + O(n) recursion stack
# Tabulation: O(n)
# Optimized: O(1)
# Greedy: O(1)
