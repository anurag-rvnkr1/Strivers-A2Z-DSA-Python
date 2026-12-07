
# QUESTION:
# Check whether an array can be partitioned into two
# subsets having equal sums.

# APPROACH:
# Equal partition is possible only when total sum is even.
# Find whether a subset with sum total // 2 exists.

from typing import List


def can_partition(nums: List[int]) -> bool:
    total = sum(nums)

    if total % 2 != 0:
        return False

    target = total // 2

    dp = [False] * (target + 1)
    dp[0] = True

    for num in nums:
        for current in range(target, num - 1, -1):
            dp[current] = (
                dp[current] or dp[current - num]
            )

    return dp[target]


# CODE:
if __name__ == "__main__":
    nums = [1, 5, 11, 5]

    print(can_partition(nums))
    # Expected output: True

    nums = [1, 2, 3, 5]

    print(can_partition(nums))
    # Expected output: False


# TIME COMPLEXITY: O(n * total_sum)
# SPACE COMPLEXITY: O(total_sum)
