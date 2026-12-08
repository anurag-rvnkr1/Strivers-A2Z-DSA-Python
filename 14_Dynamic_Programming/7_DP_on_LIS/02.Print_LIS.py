
# QUESTION:
# Return an actual Longest Increasing Subsequence.
#
# APPROACH:
# 1. Maintain the LIS length ending at each index.
# 2. Track the previous index using a parent array.
# 3. Reconstruct the sequence from the final index.


def print_lis(arr: list[int]) -> list[int]:
    n = len(arr)

    if n == 0:
        return []

    dp = [1] * n
    parent = list(range(n))

    for i in range(n):
        for previous in range(i):
            if (
                arr[previous] < arr[i]
                and dp[previous] + 1 > dp[i]
            ):
                dp[i] = dp[previous] + 1
                parent[i] = previous

    # Find the endpoint of one longest subsequence.
    last_index = max(range(n), key=lambda i: dp[i])

    result = []

    while parent[last_index] != last_index:
        result.append(arr[last_index])
        last_index = parent[last_index]

    result.append(arr[last_index])
    result.reverse()

    return result


# CODE:
if __name__ == "__main__":
    arr = [5, 4, 11, 1, 16, 8]

    answer = print_lis(arr)

    print("LIS:", answer)
    print("Length:", len(answer))

    # One valid output: [5, 11, 16]
    # Length: 3


# TIME COMPLEXITY: O(n^2)
# SPACE COMPLEXITY: O(n)
