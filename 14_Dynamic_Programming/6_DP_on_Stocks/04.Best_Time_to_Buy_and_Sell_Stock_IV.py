
# QUESTION:
# Maximize profit using at most k stock transactions.

# APPROACH:
# Track the number of purchases still allowed.
# Each purchase reduces the remaining transaction count.


# MEMOIZATION
def max_profit_memoization(
    k: int,
    prices: list[int]
) -> int:

    n = len(prices)

    if k <= 0 or n < 2:
        return 0

    dp = [
        [[None] * (k + 1) for _ in range(2)]
        for _ in range(n)
    ]

    def solve(day: int, can_buy: int, remaining: int) -> int:
        if day == n or remaining == 0:
            return 0

        if dp[day][can_buy][remaining] is not None:
            return dp[day][can_buy][remaining]

        if can_buy:
            answer = max(
                -prices[day] + solve(
                    day + 1, 0, remaining - 1
                ),
                solve(day + 1, 1, remaining)
            )
        else:
            answer = max(
                prices[day] + solve(
                    day + 1, 1, remaining
                ),
                solve(day + 1, 0, remaining)
            )

        dp[day][can_buy][remaining] = answer
        return answer

    return solve(0, 1, k)


# TABULATION
def max_profit_tabulation(
    k: int,
    prices: list[int]
) -> int:

    n = len(prices)

    if k <= 0 or n < 2:
        return 0

    dp = [
        [[0] * (k + 1) for _ in range(2)]
        for _ in range(n + 1)
    ]

    for day in range(n - 1, -1, -1):
        for remaining in range(1, k + 1):
            dp[day][1][remaining] = max(
                -prices[day] + dp[day + 1][0][remaining - 1],
                dp[day + 1][1][remaining]
            )

            dp[day][0][remaining] = max(
                prices[day] + dp[day + 1][1][remaining],
                dp[day + 1][0][remaining]
            )

    return dp[0][1][k]


# SPACE OPTIMIZATION
def max_profit_optimized(
    k: int,
    prices: list[int]
) -> int:

    if k <= 0 or len(prices) < 2:
        return 0

    ahead = [[0] * (k + 1) for _ in range(2)]

    for price in reversed(prices):
        current = [[0] * (k + 1) for _ in range(2)]

        for remaining in range(1, k + 1):
            current[1][remaining] = max(
                -price + ahead[0][remaining - 1],
                ahead[1][remaining]
            )

            current[0][remaining] = max(
                price + ahead[1][remaining],
                ahead[0][remaining]
            )

        ahead = current

    return ahead[1][k]


# CODE:
if __name__ == "__main__":
    k = 2
    prices = [2, 4, 1]

    print(max_profit_memoization(k, prices))
    print(max_profit_tabulation(k, prices))
    print(max_profit_optimized(k, prices))

    # Expected output:
    # 2
    # 2
    # 2


# TIME COMPLEXITY: O(n * k)
# SPACE COMPLEXITY:
# Memoization: O(n * k) + O(n) recursion stack
# Tabulation: O(n * k)
# Optimized: O(k)
