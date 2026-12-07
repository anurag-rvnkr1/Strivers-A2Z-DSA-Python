
# QUESTION:
# Maximize revenue by cutting a rod into pieces.
# price[i] represents the value of a piece of length i + 1.

# APPROACH:
# Treat rod cutting as an unbounded knapsack problem.
# Every piece length can be selected multiple times.

from typing import List


# MEMOIZATION
def rod_cutting_memoization(price: List[int]) -> int:
    n = len(price)

    if n == 0:
        return 0

    dp = [[None] * (n + 1) for _ in range(n)]

    def solve(i: int, remaining: int) -> int:
        if i == 0:
            return remaining * price[0]

        if dp[i][remaining] is not None:
            return dp[i][remaining]

        not_take = solve(i - 1, remaining)
        take = float("-inf")

        piece_length = i + 1

        if piece_length <= remaining:
            take = price[i] + solve(
                i, remaining - piece_length
            )

        dp[i][remaining] = max(take, not_take)
        return dp[i][remaining]

    return solve(n - 1, n)


# TABULATION
def rod_cutting_tabulation(price: List[int]) -> int:
    n = len(price)

    if n == 0:
        return 0

    dp = [[0] * (n + 1) for _ in range(n)]

    for remaining in range(n + 1):
        dp[0][remaining] = remaining * price[0]

    for i in range(1, n):
        piece_length = i + 1

        for remaining in range(n + 1):
            not_take = dp[i - 1][remaining]
            take = float("-inf")

            if piece_length <= remaining:
                take = (
                    price[i]
                    + dp[i][remaining - piece_length]
                )

            dp[i][remaining] = max(take, not_take)

    return dp[n - 1][n]


# SPACE OPTIMIZATION
def rod_cutting_optimized(price: List[int]) -> int:
    n = len(price)

    if n == 0:
        return 0

    dp = [0] * (n + 1)

    for piece_index, value in enumerate(price):
        piece_length = piece_index + 1

        # Ascending order enables repeated use of this length.
        for remaining in range(piece_length, n + 1):
            dp[remaining] = max(
                dp[remaining],
                value + dp[remaining - piece_length]
            )

    return dp[n]


# CODE:
if __name__ == "__main__":
    price = [1, 5, 8, 9, 10, 17, 17, 20]

    print(rod_cutting_memoization(price))
    print(rod_cutting_tabulation(price))
    print(rod_cutting_optimized(price))

    # Expected output:
    # 22
    # 22
    # 22


# TIME COMPLEXITY: O(n^2)
# SPACE COMPLEXITY:
# Memoization: O(n^2) + O(n) recursion stack
# Tabulation: O(n^2)
# Optimized: O(n)
