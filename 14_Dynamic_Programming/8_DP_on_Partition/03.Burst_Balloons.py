
# QUESTION:
# Burst all balloons to maximize collected coins.

# APPROACH:
# 1. Add boundary balloons with value 1.
# 2. Choose the last balloon to burst in each interval.
# 3. Combine the left and right interval results.


# MEMOIZATION
def max_coins_memoization(nums: list[int]) -> int:
    if any(num < 0 for num in nums):
        raise ValueError("Balloon values must be non-negative")

    balloons = [1] + nums + [1]
    n = len(nums)

    if n == 0:
        return 0

    dp = [[None] * (n + 2) for _ in range(n + 2)]

    def solve(i: int, j: int) -> int:
        if i > j:
            return 0

        if dp[i][j] is not None:
            return dp[i][j]

        maximum = 0

        for k in range(i, j + 1):
            coins = (
                balloons[i - 1] * balloons[k] * balloons[j + 1]
                + solve(i, k - 1)
                + solve(k + 1, j)
            )

            maximum = max(maximum, coins)

        dp[i][j] = maximum
        return maximum

    return solve(1, n)


# TABULATION
def max_coins_tabulation(nums: list[int]) -> int:
    if any(num < 0 for num in nums):
        raise ValueError("Balloon values must be non-negative")

    balloons = [1] + nums + [1]
    n = len(nums)

    dp = [[0] * (n + 2) for _ in range(n + 2)]

    for i in range(n, 0, -1):
        for j in range(i, n + 1):
            maximum = 0

            for k in range(i, j + 1):
                coins = (
                    balloons[i - 1] * balloons[k] * balloons[j + 1]
                    + dp[i][k - 1]
                    + dp[k + 1][j]
                )

                maximum = max(maximum, coins)

            dp[i][j] = maximum

    return dp[1][n]


# CODE:
if __name__ == "__main__":
    nums = [3, 1, 5, 8]

    print(max_coins_memoization(nums))
    print(max_coins_tabulation(nums))

    # Expected output:
    # 167
    # 167


# TIME COMPLEXITY:
# Memoization: O(n^3)
# Tabulation: O(n^3)
#
# SPACE COMPLEXITY:
# Memoization: O(n^2) DP + O(n) recursion stack
# Tabulation: O(n^2)
