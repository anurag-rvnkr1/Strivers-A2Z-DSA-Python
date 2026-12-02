# QUESTION:
# Given an array of card points, take exactly k cards from
# either the beginning or the end.
# Return the maximum possible score.
#
# Example:
# Input:  cardPoints = [1, 2, 3, 4, 5, 6, 1], k = 3
# Output: 12
#
# APPROACH:
# Instead of selecting cards directly, minimize the points
# discarded.
#
# 1. Calculate the total sum of all card points.
# 2. The number of discarded cards is n - k.
# 3. Find the minimum sum of any contiguous window of size n-k.
# 4. Maximum score = total sum - minimum discarded sum.
#
# Edge case:
# When k == n, all cards are selected.


def max_score(card_points: list[int], k: int) -> int:
    n = len(card_points)

    if k < 0 or k > n:
        raise ValueError("k must be between 0 and len(card_points)")

    if k == n:
        return sum(card_points)

    if k == 0:
        return 0

    window_size = n - k

    total_sum = sum(card_points)
    current_sum = sum(card_points[:window_size])

    min_window_sum = current_sum

    for right in range(window_size, n):
        current_sum += card_points[right]
        current_sum -= card_points[right - window_size]

        min_window_sum = min(
            min_window_sum,
            current_sum
        )

    return total_sum - min_window_sum


# CODE:
# print(max_score([1, 2, 3, 4, 5, 6, 1], 3))  # 12
# print(max_score([2, 2, 2], 2))  # 4
# print(max_score([9, 7, 7, 9, 7, 7, 9], 7))  # 55
# print(max_score([1, 2, 3], 0))  # 0


# TIME COMPLEXITY = O(N)
# One pass to calculate the total and one sliding-window pass.
#
# SPACE COMPLEXITY = O(1)
# Only constant extra variables are used.
