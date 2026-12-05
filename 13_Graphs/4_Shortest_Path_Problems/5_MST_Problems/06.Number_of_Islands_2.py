# QUESTION:
# Initially, an n x m grid contains only water.
# Each operation converts a cell into land.
# Return the number of islands after every operation.
#
# Islands are connected in four directions.


# APPROACH:
# Use DSU with one node for each grid cell.
# When a water cell becomes land:
# - Increment island count.
# - Check its four neighbors.
# - Union adjacent land components.
# - Decrement island count for every successful union.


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


def num_islands_2(
    n: int,
    m: int,
    operators: list[list[int]]
) -> list[int]:

    if n <= 0 or m <= 0:
        if operators:
            raise ValueError("Grid dimensions must be positive")
        return []

    dsu = DisjointSet(n * m)
    land = [[False] * m for _ in range(n)]

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    islands = 0
    answer = []

    for r, c in operators:
        if not (0 <= r < n and 0 <= c < m):
            raise ValueError("Operation coordinate out of range")

        if land[r][c]:
            answer.append(islands)
            continue

        land[r][c] = True
        islands += 1

        node = r * m + c

        for dr, dc in directions:
            nr, nc = r + dr, c + dc

            if (
                0 <= nr < n
                and 0 <= nc < m
                and land[nr][nc]
            ):
                neighbor = nr * m + nc

                if dsu.union(node, neighbor):
                    islands -= 1

        answer.append(islands)

    return answer


# CODE:
# operations = [[1, 1], [0, 1], [3, 3], [3, 4]]
# print(num_islands_2(4, 5, operations))  # [1, 1, 2, 2]
#
# operations = [[0, 0], [0, 0], [1, 1]]
# print(num_islands_2(2, 2, operations))  # [1, 1, 2]


# TIME COMPLEXITY:
# O(N * M + K * alpha(N * M)) including DSU initialization,
# where K is the number of operations.

# SPACE COMPLEXITY:
# O(N * M), DSU and land grid.
