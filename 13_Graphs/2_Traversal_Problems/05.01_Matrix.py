# QUESTION:
# Given a binary matrix, return a matrix where every cell
# contains its shortest distance to the nearest zero.
#
# Distance between adjacent cells is 1.


from collections import deque


# APPROACH:
# Use multi-source BFS.
# Add all zero cells to the queue with distance 0.
# Expand outward and assign each unvisited cell
# the distance of its parent cell plus 1.


def update_matrix(mat: list[list[int]]) -> list[list[int]]:
    if not mat or not mat[0]:
        return []

    rows, cols = len(mat), len(mat[0])

    if any(len(row) != cols for row in mat):
        raise ValueError("Matrix must be rectangular")

    distance = [[-1] * cols for _ in range(rows)]
    queue = deque()

    for r in range(rows):
        for c in range(cols):
            if mat[r][c] == 0:
                distance[r][c] = 0
                queue.append((r, c))

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    while queue:
        r, c = queue.popleft()

        for dr, dc in directions:
            nr, nc = r + dr, c + dc

            if (
                0 <= nr < rows
                and 0 <= nc < cols
                and distance[nr][nc] == -1
            ):
                distance[nr][nc] = distance[r][c] + 1
                queue.append((nr, nc))

    return distance


# CODE:
# mat = [
#     [0, 0, 0],
#     [0, 1, 0],
#     [1, 1, 1]
# ]
# print(update_matrix(mat))
# [
#     [0, 0, 0],
#     [0, 1, 0],
#     [1, 2, 1]
# ]


# TIME COMPLEXITY:
# O(M * N), each cell is visited at most once.

# SPACE COMPLEXITY:
# O(M * N), distance matrix and BFS queue.
