
# QUESTION:
# Maximize stock profit with unlimited transactions.
# After selling, the next day must be a cooldown day.

# APPROACH:
# 1. Memoization
# 2. Tabulation
# 3. Space Optimization


# MEMOIZATION
def max_profit_memoization(prices: list[int]) -> int:
    n = len(prices)
    dp = [[None] * 2 for _ in range(n)]

    def solve(day: int, can_buy: int) -> int:
        if day >= n:
            return 0

        if dp[day][can_buy] is not None:
            return dp[day][can_buy]

        if can_buy:
            buy = -prices[day] + solve(day + 1, 0)
            skip = solve(day + 1, 1)
            answer = max(buy, skip)
        else:
            sell = prices[day] + solve(day + 2, 1)
            hold = solve(day + 1, 0)
            answer = max(sell, hold)

        dp[day][can_buy] = answer
        return answer

    return solve(0, 1)


# TABULATION
def max_profit_tabulation(prices: list[int]) -> int:
    n = len(prices)
    dp = [[0] * 2 for _ in range(n + 2)]

    for day in range(n - 1, -1, -1):
        dp[day][1] = max(
            -prices[day] + dp[day + 1][0],
            dp[day + 1][1]
        )

        dp[day][0] = max(
            prices[day] + dp[day + 2][1],
            dp[day + 1][0]
        )

    return dp[0][1]


# SPACE OPTIMIZATION
def max_profit_optimized(prices: list[int]) -> int:
    # ahead1 = DP result for day + 1
    # ahead2 = DP result for day + 2
    ahead1 = [0, 0]
    ahead2 = [0, 0]

    for price in reversed(prices):
        current = [0, 0]

        current[1] = max(
            -price + ahead1[0],
            ahead1[1]
        )

        current[0] = max(
            price + ahead2[1],
            ahead1[0]
        )

        ahead2 = ahead1
        ahead1 = current

    return ahead1[1]


# CODE:
if __name__ == "__main__":
    prices = [1, 2, 3, 0, 2]

    print(max_profit_memoization(prices))
    print(max_profit_tabulation(prices))
    print(max_profit_optimized(prices))

    # Expected output:
    # 3
    # 3
    # 3


# TIME COMPLEXITY: O(n)
# SPACE COMPLEXITY:
# Memoization: O(n) DP + O(n) recursion stack
# Tabulation: O(n)
# Optimized: O(1)
