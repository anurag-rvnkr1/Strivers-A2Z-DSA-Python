
# QUESTION:
# Find the minimum cost of performing all required stick cuts.

# APPROACH:
# 1. Sort cut positions and add boundary positions 0 and n.
# 2. Try every possible first cut in an interval.
# 3. Combine left and right interval costs.


# MEMOIZATION
def min_cost_memoization(n: int, cuts: list[int]) -> int:
    if n < 0:
        raise ValueError("Stick length must be non-negative")

    if len(set(cuts)) != len(cuts):
        raise ValueError("Cut positions must be unique")

    if any(cut <= 0 or cut >= n for cut in cuts):
        raise ValueError("Every cut must be strictly inside the stick")

    positions = [0] + sorted(cuts) + [n]
    c = len(cuts)

    dp = [[None] * (c + 2) for _ in range(c + 2)]

    def solve(i: int, j: int) -> int:
        if i > j:
            return 0

        if dp[i][j] is not None:
            return dp[i][j]

        minimum = float("inf")

        for k in range(i, j + 1):
            cost = (
                positions[j + 1] - positions[i - 1]
                + solve(i, k - 1)
                + solve(k + 1, j)
            )
            minimum = min(minimum, cost)

        dp[i][j] = minimum
        return minimum

    return solve(1, c)


# TABULATION
def min_cost_tabulation(n: int, cuts: list[int]) -> int:
    positions = [0] + sorted(cuts) + [n]
    c = len(cuts)

    dp = [[0] * (c + 2) for _ in range(c + 2)]

    for i in range(c, 0, -1):
        for j in range(i, c + 1):
            minimum = float("inf")

            for k in range(i, j + 1):
                cost = (
                    positions[j + 1] - positions[i - 1]
                    + dp[i][k - 1]
                    + dp[k + 1][j]
                )
                minimum = min(minimum, cost)

            dp[i][j] = minimum

    return dp[1][c]


# CODE:
if __name__ == "__main__":
    n = 7
    cuts = [1, 3, 4, 5]

    print(min_cost_memoization(n, cuts))
    print(min_cost_tabulation(n, cuts))

    # Expected output:
    # 16
    # 16


# TIME COMPLEXITY:
# O(c^3), where c = number of cuts
#
# SPACE COMPLEXITY:
# Memoization: O(c^2) DP + O(c) recursion stack
# Tabulation: O(c^2)
