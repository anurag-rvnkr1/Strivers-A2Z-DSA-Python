# QUESTION:
# Given a binary grid, count the number of distinct islands.
#
# Two islands are identical only if their shapes match
# by translation.
# Rotation and reflection do not count as identical.


# APPROACH:
# Traverse every unvisited land cell using DFS.
# Record each cell's position relative to the island's
# starting cell.
# Store the relative coordinates as a shape signature.
# The number of unique signatures is the answer.


def count_distinct_islands(grid: list[list[int]]) -> int:
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])

    if any(len(row) != cols for row in grid):
        raise ValueError("Grid must be rectangular")

    visited = [[False] * cols for _ in range(rows)]

    directions = [
        (1, 0),
        (-1, 0),
        (0, 1),
        (0, -1)
    ]

    distinct_shapes = set()

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != 1 or visited[r][c]:
                continue

            shape = []
            stack = [(r, c)]
            visited[r][c] = True

            while stack:
                x, y = stack.pop()
                shape.append((x - r, y - c))

                for dx, dy in directions:
                    nx, ny = x + dx, y + dy

                    if (
                        0 <= nx < rows
                        and 0 <= ny < cols
                        and grid[nx][ny] == 1
                        and not visited[nx][ny]
                    ):
                        visited[nx][ny] = True
                        stack.append((nx, ny))

            distinct_shapes.add(tuple(sorted(shape)))

    return len(distinct_shapes)


# CODE:
# grid = [
#     [1, 1, 0, 1, 1],
#     [1, 0, 0, 0, 0],
#     [0, 0, 0, 1, 1],
#     [1, 1, 0, 1, 1]
# ]
# print(count_distinct_islands(grid))  # 2


# TIME COMPLEXITY:
# O(M * N * log(M * N)) with sorting each island's coordinates.
# Each land cell is visited once.

# SPACE COMPLEXITY:
# O(M * N) for visited cells, DFS stack and shape signatures.
