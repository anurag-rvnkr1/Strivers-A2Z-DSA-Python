
# QUESTION:
# Count partitions where S1 >= S2 and S1 - S2 = d.
# Return the count modulo 10^9 + 7.

# APPROACH:
# Transform the problem into counting subsets with
# target = (total_sum + d) // 2.

from typing import List

MOD = 10**9 + 7


def count_partitions(
    n: int,
    d: int,
    arr: List[int]
) -> int:

    total = sum(arr)

    if d < 0 or total < d:
        return 0

    remaining = total - d

    if remaining % 2 != 0:
        return 0

    target = (total + d) // 2

    # Count subsets with the required target sum.
    dp = [0] * (target + 1)
    dp[0] = 1

    for num in arr:
        for current in range(target, num - 1, -1):
            dp[current] = (
                dp[current] + dp[current - num]
            ) % MOD

    return dp[target]


# CODE:
if __name__ == "__main__":
    arr = [5, 2, 6, 4]
    n = len(arr)
    d = 3

    print(count_partitions(n, d, arr))
    # Expected output: 1


# TIME COMPLEXITY: O(n * total_sum)
# SPACE COMPLEXITY: O(total_sum)
