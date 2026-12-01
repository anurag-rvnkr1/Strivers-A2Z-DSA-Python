# QUESTION:
# Given an elevation map where each bar has width 1,
# calculate how much rainwater can be trapped.
#
# Example:
# Input:  [4, 2, 0, 3, 2, 5]
# Output: 9
#
# APPROACH:
# 1. Use two pointers, left and right.
# 2. Track maximum height from both directions.
# 3. Process the side with the smaller boundary height.
# 4. Water trapped at a position equals:
#    maximum boundary height - current height.
# 5. Add trapped water to the answer.

def trap_rainwater(height: list[int]) -> int:
    left = 0
    right = len(height) - 1

    left_max = 0
    right_max = 0

    water = 0

    while left <= right:
        if height[left] <= height[right]:
            if height[left] >= left_max:
                left_max = height[left]
            else:
                water += left_max - height[left]

            left += 1

        else:
            if height[right] >= right_max:
                right_max = height[right]
            else:
                water += right_max - height[right]

            right -= 1

    return water

# CODE:
# print(trap_rainwater([4, 2, 0, 3, 2, 5]))
# Output: 9
#
# print(trap_rainwater([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))
# Output: 6
#
# print(trap_rainwater([3, 0, 2, 0, 4]))
# Output: 7

# TIME COMPLEXITY = O(N)
# Each pointer moves through the array at most once.
#
# SPACE COMPLEXITY = O(1)
# Only constant extra variables are used.
