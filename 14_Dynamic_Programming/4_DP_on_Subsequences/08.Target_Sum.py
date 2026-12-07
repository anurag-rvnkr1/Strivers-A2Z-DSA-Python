
# QUESTION:
# Count ways to assign + and - signs to elements so
# that the resulting expression equals target.

# APPROACH:
# Convert Target Sum into Count Subsets with Sum K.
#
# Required subset sum = (total_sum + target) // 2.

from typing import List


def find_target_sum_ways(
    nums: List[int],
    target: int
) -> int:

    total = sum(nums)

    if abs(target) > total:
        return 0

    required = total + target

    if required < 0 or required % 2 != 0:
        return 0

    subset_target = required // 2

    dp = [0] * (subset_target + 1)
    dp[0] = 1

    for num in nums:
        for current in range(subset_target, num - 1, -1):
            dp[current] += dp[current - num]

    return dp[subset_target]


# CODE:
if __name__ == "__main__":
    nums = [1, 1, 1, 1, 1]
    target = 3

    print(find_target_sum_ways(nums, target))
    # Expected output: 5

    print(find_target_sum_ways([0, 0, 1], 1))
    # Expected output: 4


# TIME COMPLEXITY:
# O(n * (total_sum + target) / 2), when feasible.
# Commonly expressed as O(n * total_sum).
#
# SPACE COMPLEXITY: O(total_sum)
