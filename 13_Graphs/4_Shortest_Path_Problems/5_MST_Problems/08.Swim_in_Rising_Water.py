# QUESTION:
# Given an n x n elevation grid, find the minimum time
# required to travel from top-left to bottom-right.
#
# At time t, a cell can be entered only when its elevation
# is less than or equal to t.
# Movement is four-directional.


import heapq


# APPROACH:
# Use a min-heap ordered by the elevation of each cell.
# Maintain the maximum elevation encountered along the path.
# The first time the destination is popped from the heap,
# the current maximum elevation is the minimum required time.


def swim_in_water(grid: list[list[int]]) -> int:
    if not grid or not grid[0]:
        return -1

    n = len(grid)

    if any(len(row) != n for row in grid):
        raise ValueError("Grid must be square")

    visited = [[False] * n for _ in range(n)]

    heap = [(grid[0][0], 0, 0)]
    visited[0][0] = True

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    while heap:
        elevation, r, c = heapq.heappop(heap)

        if r == n - 1 and c == n - 1:
            return elevation

        for dr, dc in directions:
            nr, nc = r + dr, c + dc

            if (
                0 <= nr < n
                and 0 <= nc < n
                and not visited[nr][nc]
            ):
                visited[nr][nc] = True

                next_time = max(
                    elevation,
                    grid[nr][nc]
                )

                heapq.heappush(
                    heap,
                    (next_time, nr, nc)
                )

    return -1


# CODE:
# grid = [
#     [0, 2],
#     [1, 3]
# ]
# print(swim_in_water(grid))  # 3
#
# grid = [
#     [0, 1, 2, 3, 4],
#     [24, 23, 22, 21, 5],
#     [12, 13, 14, 15, 16],
#     [11, 17, 18, 19, 20],
#     [10, 9, 8, 7, 6]
# ]
# print(swim_in_water(grid))  # 16


# TIME COMPLEXITY:
# O(N^2 * log(N^2)) = O(N^2 * log N).

# SPACE COMPLEXITY:
# O(N^2), visited matrix and heap.
