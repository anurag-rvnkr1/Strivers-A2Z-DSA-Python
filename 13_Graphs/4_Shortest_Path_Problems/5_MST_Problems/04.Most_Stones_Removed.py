# QUESTION:
# Given stones placed at unique coordinates,
# remove the maximum number of stones.
#
# A stone can be removed if another remaining stone
# shares its row or column.


# APPROACH:
# Model rows and columns as separate DSU nodes.
# Union a stone's row with its column.
# Stones connected through rows or columns form components.
#
# Maximum removable stones = total stones - components.


class DisjointSet:

    def __init__(self, n: int):
        self.parent = list(range(n))
        self.size = [1] * n
        self.components = n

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
        self.components -= 1
        return True


def remove_stones(stones: list[list[int]]) -> int:
    if not stones:
        return 0

    rows = [x for x, _ in stones]
    cols = [y for _, y in stones]

    # Coordinate compression handles arbitrary and negative coordinates.
    row_id = {value: i for i, value in enumerate(set(rows))}
    col_offset = len(row_id)
    col_id = {
        value: col_offset + i
        for i, value in enumerate(set(cols))
    }

    dsu = DisjointSet(
        len(row_id) + len(col_id)
    )

    used_nodes = set()

    for x, y in stones:
        r = row_id[x]
        c = col_id[y]

        dsu.union(r, c)
        used_nodes.add(r)
        used_nodes.add(c)

    components = len({
        dsu.find(node)
        for node in used_nodes
    })

    return len(stones) - components


# CODE:
# stones = [
#     [0, 0], [0, 1], [1, 0],
#     [1, 2], [2, 1], [2, 2]
# ]
# print(remove_stones(stones))  # 5
#
# print(remove_stones([[0, 0]]))  # 0


# TIME COMPLEXITY:
# O(N * alpha(N)) expected, excluding coordinate hashing costs.

# SPACE COMPLEXITY:
# O(N), DSU and coordinate maps.
