
# QUESTION:
# Maximize training points over n days.
# There are 3 activities each day.
# The same activity cannot be performed on consecutive days.

# APPROACH:
# 1. Memoization
# 2. Tabulation
# 3. Space Optimization

from typing import List


# MEMOIZATION
def ninja_training_memoization(
    points: List[List[int]]
) -> int:

    n = len(points)

    if n == 0:
        return 0

    # last = 0, 1, 2: activity unavailable today
    # last = 3: no restriction
    dp = [[-1] * 4 for _ in range(n)]

    def solve(day: int, last: int) -> int:
        if day == 0:
            return max(
                points[0][activity]
                for activity in range(3)
                if activity != last
            ) if last != 3 else max(points[0])

        if dp[day][last] != -1:
            return dp[day][last]

        best = 0

        for activity in range(3):
            if activity != last:
                current = (
                    points[day][activity]
                    + solve(day - 1, activity)
                )
                best = max(best, current)

        dp[day][last] = best
        return best

    return solve(n - 1, 3)


# TABULATION
def ninja_training_tabulation(
    points: List[List[int]]
) -> int:

    n = len(points)

    if n == 0:
        return 0

    dp = [[0] * 4 for _ in range(n)]

    for last in range(4):
        dp[0][last] = max(
            points[0][activity]
            for activity in range(3)
            if activity != last
        ) if last != 3 else max(points[0])

    for day in range(1, n):
        for last in range(4):
            for activity in range(3):
                if activity != last:
                    dp[day][last] = max(
                        dp[day][last],
                        points[day][activity]
                        + dp[day - 1][activity]
                    )

    return dp[n - 1][3]


# SPACE OPTIMIZATION
def ninja_training_optimized(
    points: List[List[int]]
) -> int:

    n = len(points)

    if n == 0:
        return 0

    prev = [0] * 4

    for last in range(4):
        prev[last] = max(
            points[0][activity]
            for activity in range(3)
            if activity != last
        ) if last != 3 else max(points[0])

    for day in range(1, n):
        current = [0] * 4

        for last in range(4):
            for activity in range(3):
                if activity != last:
                    current[last] = max(
                        current[last],
                        points[day][activity] + prev[activity]
                    )

        prev = current

    return prev[3]


# CODE:
if __name__ == "__main__":
    points = [
        [1, 2, 5],
        [3, 1, 1],
        [3, 3, 3]
    ]

    print(ninja_training_memoization(points))
    print(ninja_training_tabulation(points))
    print(ninja_training_optimized(points))

    # Expected output:
    # 11
    # 11
    # 11


# TIME COMPLEXITY:
# Memoization: O(n * 4 * 3) = O(n)
# Tabulation: O(n * 4 * 3) = O(n)
# Optimized: O(n * 4 * 3) = O(n)
#
# SPACE COMPLEXITY:
# Memoization: O(n) DP + O(n) recursion stack
# Tabulation: O(n * 4) = O(n)
# Optimized: O(4) = O(1)
