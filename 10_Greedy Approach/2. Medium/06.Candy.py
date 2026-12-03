# QUESTION:
# There are N children standing in a line.
# Each child has a rating.
#
# Rules:
# 1. Every child must receive at least one candy.
# 2. A child with a higher rating than an adjacent child
#    must receive more candies than that neighbor.
#
# Find the minimum total number of candies required.
#
# Example:
# Input:  [1, 0, 2]
# Output: 5
#
# Distribution: [2, 1, 2]
#
# APPROACH:
# 1. Give every child one candy initially.
# 2. Traverse left to right:
#    If current rating > previous rating,
#    give one more candy than the previous child.
# 3. Traverse right to left:
#    If current rating > next rating,
#    ensure current candies > next candies.
# 4. Return the total.


def candy(ratings: list[int]) -> int:
    n = len(ratings)

    if n == 0:
        return 0

    candies = [1] * n

    # Left-to-right pass.
    for i in range(1, n):
        if ratings[i] > ratings[i - 1]:
            candies[i] = candies[i - 1] + 1

    # Right-to-left pass.
    for i in range(n - 2, -1, -1):
        if ratings[i] > ratings[i + 1]:
            candies[i] = max(
                candies[i],
                candies[i + 1] + 1
            )

    return sum(candies)


# CODE:
# print(candy([1, 0, 2]))  # 5
# print(candy([1, 2, 2]))  # 4
# print(candy([1, 3, 4, 5, 2]))  # 11
# print(candy([]))  # 0


# TIME COMPLEXITY = O(N)
# Two passes through the ratings.
#
# SPACE COMPLEXITY = O(N)
# Candy distribution array.
