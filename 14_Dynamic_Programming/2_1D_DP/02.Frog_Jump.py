
# QUESTION:
# Find the minimum energy required for a frog to reach
# the last stair. The frog can jump 1 or 2 steps.

# APPROACH:
# 1. Recursion
# 2. Memoization
# 3. Tabulation
# 4. Space Optimization

from typing import List


# RECURSION
def frog_recursive(index: int, height: List[int]) -> int:
    if index == 0:
        return 0

    one_step = (
        frog_recursive(index - 1, height)
        + abs(height[index] - height[index - 1])
    )

    two_steps = float("inf")

    if index > 1:
        two_steps = (
            frog_recursive(index - 2, height)
            + abs(height[index] - height[index - 2])
        )

    return min(one_step, two_steps)


# MEMOIZATION
def frog_memoization(height: List[int]) -> int:
    n = len(height)

    if n == 0:
        return 0

    dp = [-1] * n

    def solve(index: int) -> int:
        if index == 0:
            return 0

        if dp[index] != -1:
            return dp[index]

        one_step = (
            solve(index - 1)
            + abs(height[index] - height[index - 1])
        )

        two_steps = float("inf")

        if index > 1:
            two_steps = (
                solve(index - 2)
                + abs(height[index] - height[index - 2])
            )

        dp[index] = min(one_step, two_steps)
        return dp[index]

    return solve(n - 1)


# TABULATION
def frog_tabulation(height: List[int]) -> int:
    n = len(height)

    if n <= 1:
        return 0

    dp = [0] * n

    for i in range(1, n):
        one_step = dp[i - 1] + abs(
            height[i] - height[i - 1]
        )

        two_steps = float("inf")

        if i > 1:
            two_steps = dp[i - 2] + abs(
                height[i] - height[i - 2]
            )

        dp[i] = min(one_step, two_steps)

    return dp[n - 1]


# SPACE OPTIMIZATION
def frog_optimized(height: List[int]) -> int:
    n = len(height)

    if n <= 1:
        return 0

    prev2 = 0
    prev1 = 0

    for i in range(1, n):
        one_step = prev1 + abs(
            height[i] - height[i - 1]
        )

        two_steps = float("inf")

        if i > 1:
            two_steps = prev2 + abs(
                height[i] - height[i - 2]
            )

        current = min(one_step, two_steps)

        prev2 = prev1
        prev1 = current

    return prev1


# CODE:
if __name__ == "__main__":
    height = [10, 20, 30, 10]

    print("Recursion:", frog_recursive(len(height) - 1, height))
    print("Memoization:", frog_memoization(height))
    print("Tabulation:", frog_tabulation(height))
    print("Optimized:", frog_optimized(height))

    # Expected output:
    # 20
    # 20
    # 20
    # 20


# TIME COMPLEXITY:
# Recursion: O(2^n)
# Memoization: O(n)
# Tabulation: O(n)
# Optimized: O(n)
#
# SPACE COMPLEXITY:
# Recursion: O(n) recursion stack
# Memoization: O(n) DP array + recursion stack
# Tabulation: O(n)
# Optimized: O(1)
