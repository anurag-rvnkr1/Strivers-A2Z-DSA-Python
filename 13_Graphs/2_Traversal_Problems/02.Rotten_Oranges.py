# QUESTION:
# Given a grid:
# 0 = empty cell
# 1 = fresh orange
# 2 = rotten orange
#
# Every minute, a rotten orange makes its four-directionally
# adjacent fresh oranges rotten.
# Return the minimum minutes required to rot all oranges.
# Return -1 if some fresh oranges can never rot.


from collections import deque


# APPROACH:
# Use multi-source BFS.
# Initially insert every rotten orange into the queue.
# Process all rotten oranges level by level.
# Each BFS level represents one minute.


def oranges_rotting(grid: list[list[int]]) -> int:
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])

    if any(len(row) != cols for row in grid):
        raise ValueError("Grid must be rectangular")

    queue = deque()
    fresh = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c))
            elif grid[r][c] == 1:
                fresh += 1

    if fresh == 0:
        return 0

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    minutes = 0

    while queue and fresh > 0:
        for _ in range(len(queue)):
            r, c = queue.popleft()

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if (
                    0 <= nr < rows
                    and 0 <= nc < cols
                    and grid[nr][nc] == 1
                ):
                    grid[nr][nc] = 2
                    fresh -= 1
                    queue.append((nr, nc))

        minutes += 1

    return minutes if fresh == 0 else -1


# CODE:
# grid = [
#     [2, 1, 1],
#     [1, 1, 0],
#     [0, 1, 1]
# ]
# print(oranges_rotting(grid))  # 4
#
# grid = [
#     [2, 1, 1],
#     [0, 1, 1],
#     [1, 0, 1]
# ]
# print(oranges_rotting(grid))  # -1
#
# print(oranges_rotting([[0, 2]]))  # 0


# TIME COMPLEXITY:
# O(M * N), each cell is processed at most once.

# SPACE COMPLEXITY:
# O(M * N), BFS queue in the worst case.
