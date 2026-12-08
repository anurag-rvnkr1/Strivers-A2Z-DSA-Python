
# QUESTION:
# Find the largest divisible subset.
# Every pair must satisfy:
# a % b == 0 or b % a == 0.

# APPROACH:
# 1. Sort the array.
# 2. Use DP to find the longest divisible chain.
# 3. Reconstruct the subset using parent indices.


def largest_divisible_subset(nums: list[int]) -> list[int]:
    if not nums:
        return []

    if any(num <= 0 for num in nums):
        raise ValueError("All numbers must be positive")

    nums = sorted(nums)
    n = len(nums)

    dp = [1] * n
    parent = list(range(n))

    for i in range(n):
        for previous in range(i):
            if (
                nums[i] % nums[previous] == 0
                and dp[previous] + 1 > dp[i]
            ):
                dp[i] = dp[previous] + 1
                parent[i] = previous

    last_index = max(range(n), key=lambda i: dp[i])

    result = []

    while parent[last_index] != last_index:
        result.append(nums[last_index])
        last_index = parent[last_index]

    result.append(nums[last_index])
    result.reverse()

    return result


# CODE:
if __name__ == "__main__":
    nums = [1, 2, 4, 8]

    answer = largest_divisible_subset(nums)

    print("Largest Divisible Subset:", answer)
    print("Length:", len(answer))

    # Expected output:
    # [1, 2, 4, 8]
    # Length: 4


# TIME COMPLEXITY: O(n^2)
# SPACE COMPLEXITY: O(n)
