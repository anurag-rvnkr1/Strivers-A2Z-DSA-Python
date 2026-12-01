# QUESTION:
# Given a binary matrix, find the largest rectangle containing
# only 1s and return its area.
#
# Example:
# Input:
# [
#   ["1","0","1","0","0"],
#   ["1","0","1","1","1"],
#   ["1","1","1","1","1"],
#   ["1","0","0","1","0"]
# ]
#
# Output: 6
#
# APPROACH:
# 1. Treat every matrix row as the base of a histogram.
# 2. Maintain the height of consecutive 1s in each column.
# 3. If the current cell is 1, increment its histogram height.
# 4. If it is 0, reset its height to zero.
# 5. Find the largest rectangle in the histogram for each row.
# 6. Return the maximum area across all rows.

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

def maximal_rectangle(matrix: list[list[str]]) -> int:
    if not matrix or not matrix[0]:
        return 0

    rows = len(matrix)
    cols = len(matrix[0])

    heights = [0] * cols
    max_area = 0

    for row in matrix:
        for col in range(cols):
            if row[col] == "1" or row[col] == 1:
                heights[col] += 1
            else:
                heights[col] = 0

        max_area = max(
            max_area,
            largest_rectangle_area(heights)
        )

    return max_area

# CODE:
# matrix = [
#     ["1", "0", "1", "0", "0"],
#     ["1", "0", "1", "1", "1"],
#     ["1", "1", "1", "1", "1"],
#     ["1", "0", "0", "1", "0"]
# ]
#
# print(maximal_rectangle(matrix))  # 6
#
# print(maximal_rectangle([["0"]]))  # 0
# print(maximal_rectangle([["1"]]))  # 1

# TIME COMPLEXITY = O(R * C)
# R = number of rows, C = number of columns.
# Every row's histogram is processed in O(C).
#
# SPACE COMPLEXITY = O(C)
# Histogram heights and monotonic stack.
