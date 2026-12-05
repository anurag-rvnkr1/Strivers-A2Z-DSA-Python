# QUESTION:
# Given an n x n binary grid, change at most one 0 to 1.
# Return the maximum possible island size after this operation.
#
# An island uses four-directional connectivity.


# APPROACH:
# First union all adjacent land cells using DSU.
# Then examine every water cell.
# Its resulting island size is:
# 1 + sum of sizes of unique adjacent island components.
#
# Also handle the cases where the grid is already all land
# or all water.


class DisjointSet:

    def __init__(self, n: int):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, node: int) -> int:
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])
        return self.parent[node]

    def union(self, u: int, v: int) -> bool:
        ru, rv = self.find(u), self.find(v)

        if ru == rv:
            return False

        if self.size[ru] < self.size[rv]:
            ru, rv = rv, ru

        self.parent[rv] = ru
        self.size[ru] += self.size[rv]
        return True

    def get_size(self, node: int) -> int:
        return self.size[self.find(node)]


def largest_island(grid: list[list[int]]) -> int:
    if not grid or not grid[0]:
        return 0

    n = len(grid)

    if any(len(row) != n for row in grid):
        raise ValueError("Grid must be square")

    dsu = DisjointSet(n * n)

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    # Union all adjacent land cells.
    for r in range(n):
        for c in range(n):
            if grid[r][c] != 1:
                continue

            node = r * n + c

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if (
                    0 <= nr < n
                    and 0 <= nc < n
                    and grid[nr][nc] == 1
                ):
                    neighbor = nr * n + nc
                    dsu.union(node, neighbor)

    maximum = max(
        dsu.get_size(r * n + c)
        for r in range(n)
        for c in range(n)
        if grid[r][c] == 1
    ) if any(1 in row for row in grid) else 0

    # Try changing every water cell into land.
    for r in range(n):
        for c in range(n):
            if grid[r][c] == 1:
                continue

            unique_roots = set()
            total = 1

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if (
                    0 <= nr < n
                    and 0 <= nc < n
                    and grid[nr][nc] == 1
                ):
                    root = dsu.find(nr * n + nc)
                    unique_roots.add(root)

            for root in unique_roots:
                total += dsu.size[root]

            maximum = max(maximum, total)

    return maximum


# CODE:
# grid = [[1, 0], [0, 1]]
# print(largest_island(grid))  # 3
#
# grid = [[1, 1], [1, 0]]
# print(largest_island(grid))  # 4
#
# grid = [[1, 1], [1, 1]]
# print(largest_island(grid))  # 4
#
# grid = [[0, 0], [0, 0]]
# print(largest_island(grid))  # 1


# TIME COMPLEXITY:
# O(N^2 * alpha(N^2)) amortized.

# SPACE COMPLEXITY:
# O(N^2), DSU.
