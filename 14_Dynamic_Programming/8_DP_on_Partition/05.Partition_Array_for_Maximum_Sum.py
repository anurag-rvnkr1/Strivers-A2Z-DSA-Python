
# QUESTION:
# Partition an array into contiguous blocks of length
# at most k, maximizing the sum of block maximums
# multiplied by their respective block lengths.

# APPROACH:
# 1. DP from right to left.
# 2. Try every valid block length from 1 to k.
# 3. Maintain the maximum element in each candidate block.


# MEMOIZATION
def max_sum_partition_memoization(
    arr: list[int],
    k: int
) -> int:

    n = len(arr)

    if k <= 0 and n > 0:
        raise ValueError("k must be positive")

    dp = [None] * n

    def solve(i: int) -> int:
        if i == n:
            return 0

        if dp[i] is not None:
            return dp[i]

        maximum = float("-inf")
        best = float("-inf")

        for j in range(i, min(i + k, n)):
            maximum = max(maximum, arr[j])
            length = j - i + 1

            candidate = (
                maximum * length
                + solve(j + 1)
            )

            best = max(best, candidate)

        dp[i] = best
        return best

    return solve(0)


# TABULATION
def max_sum_partition_tabulation(
    arr: list[int],
    k: int
) -> int:

    n = len(arr)

    if k <= 0 and n > 0:
        raise ValueError("k must be positive")

    dp = [0] * (n + 1)

    for i in range(n - 1, -1, -1):
        maximum = float("-inf")
        best = float("-inf")

        for j in range(i, min(i + k, n)):
            maximum = max(maximum, arr[j])
            length = j - i + 1

            candidate = (
                maximum * length
                + dp[j + 1]
            )

            best = max(best, candidate)

        dp[i] = best

    return dp[0]


# CODE:
if __name__ == "__main__":
    arr = [1, 15, 7, 9, 2, 5, 10]
    k = 3

    print(max_sum_partition_memoization(arr, k))
    print(max_sum_partition_tabulation(arr, k))

    # Expected output:
    # 84
    # 84


# TIME COMPLEXITY: O(n * k)
# SPACE COMPLEXITY:
# Memoization: O(n) DP + O(n) recursion stack
# Tabulation: O(n)
