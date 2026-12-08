
# QUESTION:
# Maximize profit with unlimited transactions.
# Pay transaction fee once for every completed transaction.

# APPROACH:
# 1. Memoization
# 2. Tabulation
# 3. Space Optimization


# MEMOIZATION
def max_profit_memoization(
    prices: list[int],
    fee: int
) -> int:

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
            answer = max(buy, skip)
        else:
            sell = (
                prices[day] - fee
                + solve(day + 1, 1)
            )
            hold = solve(day + 1, 0)
            answer = max(sell, hold)

        dp[day][can_buy] = answer
        return answer

    return solve(0, 1)


# TABULATION
def max_profit_tabulation(
    prices: list[int],
    fee: int
) -> int:

    n = len(prices)
    dp = [[0] * 2 for _ in range(n + 1)]

    for day in range(n - 1, -1, -1):
        dp[day][1] = max(
            -prices[day] + dp[day + 1][0],
            dp[day + 1][1]
        )

        dp[day][0] = max(
            prices[day] - fee + dp[day + 1][1],
            dp[day + 1][0]
        )

    return dp[0][1]


# SPACE OPTIMIZATION
def max_profit_optimized(
    prices: list[int],
    fee: int
) -> int:

    ahead_buy = 0
    ahead_hold = 0

    for price in reversed(prices):
        current_buy = max(
            -price + ahead_hold,
            ahead_buy
        )

        current_hold = max(
            price - fee + ahead_buy,
            ahead_hold
        )

        ahead_buy = current_buy
        ahead_hold = current_hold

    return ahead_buy


# CODE:
if __name__ == "__main__":
    prices = [1, 3, 2, 8, 4, 9]
    fee = 2

    print(max_profit_memoization(prices, fee))
    print(max_profit_tabulation(prices, fee))
    print(max_profit_optimized(prices, fee))

    # Expected output:
    # 8
    # 8
    # 8


# TIME COMPLEXITY: O(n)
# SPACE COMPLEXITY:
# Memoization: O(n) DP + O(n) recursion stack
# Tabulation: O(n)
# Optimized: O(1)
