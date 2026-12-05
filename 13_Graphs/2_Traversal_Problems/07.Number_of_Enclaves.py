# QUESTION:
# Given a binary grid:
# 0 = sea
# 1 = land
#
# Count land cells from which it is impossible
# to walk off the grid boundary.


from collections import deque


# APPROACH:
# All land connected to a boundary can escape.
# Start multi-source BFS from every boundary land cell.
# Mark all reachable land as visited.
# Count the remaining land cells.


def num_enclaves(grid: list[list[int]]) -> int:
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])

    if any(len(row) != cols for row in grid):
        raise ValueError("Grid must be rectangular")

    queue = deque()

    def add_boundary_land(r: int, c: int) -> None:
        if grid[r][c] == 1:
            grid[r][c] = 0
            queue.append((r, c))

    for c in range(cols):
        add_boundary_land(0, c)
        add_boundary_land(rows - 1, c)

    for r in range(rows):
        add_boundary_land(r, 0)
        add_boundary_land(r, cols - 1)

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
                and grid[nr][nc] == 1
            ):
                grid[nr][nc] = 0
                queue.append((nr, nc))

    return sum(sum(row) for row in grid)


# CODE:
# grid = [
#     [0, 0, 0, 0],
#     [1, 0, 1, 0],
#     [0, 1, 1, 0],
#     [0, 0, 0, 0]
# ]
# print(num_enclaves(grid))  # 3


# TIME COMPLEXITY:
# O(M * N), every cell is processed at most once.

# SPACE COMPLEXITY:
# O(M * N), BFS queue in the worst case.
