
# QUESTION:
# Find the minimum energy required for a frog to reach
# the last stair when it can jump up to k steps.

# APPROACH:
# Try every valid jump from 1 to k positions.
# Select the jump that produces the minimum total energy.

from typing import List


# RECURSION
def frog_k_recursive(
    index: int,
    k: int,
    height: List[int]
) -> int:

    if index == 0:
        return 0

    minimum = float("inf")

    for jump in range(1, k + 1):
        previous = index - jump

        if previous >= 0:
            energy = (
                frog_k_recursive(previous, k, height)
                + abs(height[index] - height[previous])
            )

            minimum = min(minimum, energy)

    return minimum


# MEMOIZATION
def frog_k_memoization(
    height: List[int],
    k: int
) -> int:

    n = len(height)

    if n <= 1:
        return 0

    if k <= 0:
        raise ValueError("k must be positive when n > 1")

    dp = [-1] * n

    def solve(index: int) -> int:
        if index == 0:
            return 0

        if dp[index] != -1:
            return dp[index]

        minimum = float("inf")

        for jump in range(1, k + 1):
            previous = index - jump

            if previous >= 0:
                energy = (
                    solve(previous)
                    + abs(height[index] - height[previous])
                )

                minimum = min(minimum, energy)

        dp[index] = minimum
        return dp[index]

    return solve(n - 1)


# TABULATION
def frog_k_tabulation(
    height: List[int],
    k: int
) -> int:

    n = len(height)

    if n <= 1:
        return 0

    if k <= 0:
        raise ValueError("k must be positive when n > 1")

    dp = [float("inf")] * n
    dp[0] = 0

    for i in range(1, n):
        for jump in range(1, k + 1):
            previous = i - jump

            if previous >= 0:
                energy = (
                    dp[previous]
                    + abs(height[i] - height[previous])
                )

                dp[i] = min(dp[i], energy)

    return dp[n - 1]


# CODE:
if __name__ == "__main__":
    n = 4
    k = 2
    height = [10, 40, 30, 10]

    print("Recursion:", frog_k_recursive(n - 1, k, height))
    print("Memoization:", frog_k_memoization(height, k))
    print("Tabulation:", frog_k_tabulation(height, k))

    # Expected output:
    # 40
    # 40
    # 40


# TIME COMPLEXITY:
# Recursion: O(k^n) upper bound
# Memoization: O(n * k)
# Tabulation: O(n * k)
#
# SPACE COMPLEXITY:
# Recursion: O(n) recursion stack
# Memoization: O(n) DP array + recursion stack
# Tabulation: O(n)
