# QUESTION:
# Given histogram bar heights, find the largest rectangular area.
# Every bar has width 1.
#
# Example:
# Input:  [2, 1, 5, 6, 2, 3]
# Output: 10
#
# APPROACH:
# 1. Maintain a stack of indices with increasing heights.
# 2. When a shorter bar is encountered, pop taller bars.
# 3. For every popped bar:
#    height = heights[popped_index]
#    width = right boundary - left boundary - 1
# 4. Calculate area and update maximum.
# 5. Add a virtual zero-height bar at the end to flush the stack.

def largest_rectangle_area(heights: list[int]) -> int:
    stack = []
    max_area = 0

    for i in range(len(heights) + 1):
        current_height = heights[i] if i < len(heights) else 0

        while stack and heights[stack[-1]] > current_height:
            height = heights[stack.pop()]

            left_boundary = stack[-1] if stack else -1
            width = i - left_boundary - 1

            max_area = max(max_area, height * width)

        stack.append(i)

    return max_area

# CODE:
# print(largest_rectangle_area([2, 1, 5, 6, 2, 3]))
# Output: 10
#
# print(largest_rectangle_area([2, 4]))
# Output: 4
#
# print(largest_rectangle_area([2, 2, 2]))
# Output: 6
#
# print(largest_rectangle_area([]))
# Output: 0

# TIME COMPLEXITY = O(N)
# Every index is pushed and popped at most once.
#
# SPACE COMPLEXITY = O(N)
# Monotonic stack.
