
# QUESTION:
# Divide an array into two subsets and minimize
# the absolute difference between their sums.

# APPROACH:
# Find all reachable subset sums up to total_sum // 2.
# The largest reachable sum gives the minimum difference.

from typing import List


def minimum_sum_partition(arr: List[int]) -> int:
    total = sum(arr)
    target = total // 2

    dp = [False] * (target + 1)
    dp[0] = True

    for num in arr:
        for current in range(target, num - 1, -1):
            dp[current] = (
                dp[current] or dp[current - num]
            )

    for subset_sum in range(target, -1, -1):
        if dp[subset_sum]:
            return total - 2 * subset_sum

    return total


# CODE:
if __name__ == "__main__":
    arr = [1, 6, 11, 5]

    print(minimum_sum_partition(arr))
    # Expected output: 1


# TIME COMPLEXITY: O(n * total_sum)
# SPACE COMPLEXITY: O(total_sum)
