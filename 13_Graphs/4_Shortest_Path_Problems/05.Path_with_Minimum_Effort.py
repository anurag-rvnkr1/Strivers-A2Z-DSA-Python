# QUESTION:
# Given a height matrix, move from top-left to bottom-right.
# The effort of a path is the maximum absolute height
# difference between consecutive cells.
# Return the minimum possible effort.


import heapq


# APPROACH:
# Use a modified Dijkstra algorithm.
# Distance of a cell means the minimum possible maximum
# height difference along a path to that cell.
#
# New effort = max(current effort, edge height difference).


def minimum_effort_path(heights: list[list[int]]) -> int:
    if not heights or not heights[0]:
        return 0

    rows, cols = len(heights), len(heights[0])

    if any(len(row) != cols for row in heights):
        raise ValueError("Matrix must be rectangular")

    distance = [
        [float("inf")] * cols
        for _ in range(rows)
    ]

    distance[0][0] = 0
    heap = [(0, 0, 0)]

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    while heap:
        effort, r, c = heapq.heappop(heap)

        if effort != distance[r][c]:
            continue

        if r == rows - 1 and c == cols - 1:
            return effort

        for dr, dc in directions:
            nr, nc = r + dr, c + dc

            if 0 <= nr < rows and 0 <= nc < cols:
                edge_effort = abs(heights[r][c] - heights[nr][nc])
                new_effort = max(effort, edge_effort)

                if new_effort < distance[nr][nc]:
                    distance[nr][nc] = new_effort
                    heapq.heappush(heap, (new_effort, nr, nc))

    return -1


# CODE:
# heights = [
#     [1, 2, 2],
#     [3, 8, 2],
#     [5, 3, 5]
# ]
# print(minimum_effort_path(heights))  # 2
#
# heights = [
#     [1, 2, 3],
#     [3, 8, 4],
#     [5, 3, 5]
# ]
# print(minimum_effort_path(heights))  # 1
#
# print(minimum_effort_path([[7]]))  # 0


# TIME COMPLEXITY:
# O(R * C * log(R * C))

# SPACE COMPLEXITY:
# O(R * C), distance matrix and heap.
