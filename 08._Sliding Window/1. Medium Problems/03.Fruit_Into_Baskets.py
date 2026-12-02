# QUESTION:
# Given an array where each element represents a fruit type,
# find the longest contiguous subarray containing at most
# two distinct fruit types.
#
# Example:
# Input:  [1, 2, 1]
# Output: 3
#
# APPROACH:
# 1. Use a sliding window and a frequency dictionary.
# 2. Add each fruit to the current window.
# 3. If the window contains more than two fruit types,
#    shrink from the left.
# 4. Keep track of the maximum valid window length.


def total_fruits(fruits: list[int]) -> int:
    frequency = {}
    left = 0
    max_fruits = 0

    for right, fruit in enumerate(fruits):

        frequency[fruit] = frequency.get(fruit, 0) + 1

        while len(frequency) > 2:
            left_fruit = fruits[left]

            frequency[left_fruit] -= 1

            if frequency[left_fruit] == 0:
                del frequency[left_fruit]

            left += 1

        max_fruits = max(max_fruits, right - left + 1)

    return max_fruits


# CODE:
# print(total_fruits([1, 2, 1]))  # 3
# print(total_fruits([0, 1, 2, 2]))  # 3
# print(total_fruits([1, 2, 3, 2, 2]))  # 4
# print(total_fruits([1, 1, 1, 1]))  # 4


# TIME COMPLEXITY = O(N)
# Each element enters and leaves the window at most once.
#
# SPACE COMPLEXITY = O(1)
# The frequency dictionary contains at most two fruit types.
