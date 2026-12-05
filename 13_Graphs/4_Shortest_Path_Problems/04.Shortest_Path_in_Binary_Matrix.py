# QUESTION:
# Given an n x n binary grid:
# 0 = open cell
# 1 = blocked cell
#
# Find the shortest clear path from top-left to bottom-right.
# Movement is allowed in all 8 directions.
# Path length counts the number of visited cells.
# Return -1 if no path exists.


from collections import deque


# APPROACH:
# Use BFS because each move has equal cost.
# Start at (0, 0) with distance 1.
# Explore all 8 neighboring cells.


def shortest_path_binary_matrix(grid: list[list[int]]) -> int:
    if not grid or not grid[0]:
        return -1

    n = len(grid)

    if any(len(row) != n for row in grid):
        raise ValueError("Grid must be square")

    if grid[0][0] != 0 or grid[n - 1][n - 1] != 0:
        return -1

    directions = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),            (0, 1),
        (1, -1),  (1, 0),  (1, 1)
    ]

    queue = deque([(0, 0, 1)])
    grid[0][0] = 1  # Mark visited.

    while queue:
        r, c, distance = queue.popleft()

        if r == n - 1 and c == n - 1:
            return distance

        for dr, dc in directions:
            nr, nc = r + dr, c + dc

            if (
                0 <= nr < n
                and 0 <= nc < n
                and grid[nr][nc] == 0
            ):
                grid[nr][nc] = 1
                queue.append((nr, nc, distance + 1))

    return -1


# CODE:
# grid = [[0, 1], [1, 0]]
# print(shortest_path_binary_matrix(grid))  # 2
#
# grid = [
#     [0, 0, 0],
#     [1, 1, 0],
#     [1, 1, 0]
# ]
# print(shortest_path_binary_matrix(grid))  # 4


# TIME COMPLEXITY:
# O(N^2)

# SPACE COMPLEXITY:
# O(N^2), BFS queue.
