
# QUESTION:
# Find the length of the Longest Bitonic Subsequence.
# It must strictly increase and then strictly decrease.

# APPROACH:
# 1. Calculate LIS ending at every index.
# 2. Calculate LDS starting at every index.
# 3. Combine both lengths, subtracting the peak once.


def longest_bitonic_subsequence(nums: list[int]) -> int:
    n = len(nums)

    if n == 0:
        return 0

    increasing = [1] * n
    decreasing = [1] * n

    # LIS ending at every index.
    for i in range(n):
        for previous in range(i):
            if nums[previous] < nums[i]:
                increasing[i] = max(
                    increasing[i],
                    increasing[previous] + 1
                )

    # LDS starting at every index.
    for i in range(n - 1, -1, -1):
        for following in range(i + 1, n):
            if nums[following] < nums[i]:
                decreasing[i] = max(
                    decreasing[i],
                    decreasing[following] + 1
                )

    answer = 0

    for i in range(n):
        # Require both an increasing and decreasing side.
        if increasing[i] > 1 and decreasing[i] > 1:
            answer = max(
                answer,
                increasing[i] + decreasing[i] - 1
            )

    return answer


# CODE:
if __name__ == "__main__":
    nums = [1, 11, 2, 10, 4, 5, 2, 1]

    print(longest_bitonic_subsequence(nums))
    # Expected output: 6


# TIME COMPLEXITY: O(n^2)
# SPACE COMPLEXITY: O(n)
