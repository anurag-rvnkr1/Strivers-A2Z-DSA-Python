# QUESTION:
# Given n computers and network connections,
# find the minimum number of cable moves needed
# to connect all computers.
#
# Return -1 if there are not enough cables.


# APPROACH:
# A connected network with n computers needs at least n - 1 cables.
# First check whether enough cables exist.
# Use DSU to count connected components.
# Minimum required operations = components - 1.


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


def make_connected(
    n: int,
    connections: list[list[int]]
) -> int:

    if n <= 1:
        return 0

    if len(connections) < n - 1:
        return -1

    dsu = DisjointSet(n)

    for u, v in connections:
        dsu.union(u, v)

    return dsu.components - 1


# CODE:
# print(make_connected(4, [[0, 1], [0, 2], [1, 2]]))  # 1
# print(make_connected(6, [[0, 1], [0, 2], [0, 3], [1, 2]]))  # -1
# print(make_connected(5, [
#     [0, 1], [0, 2], [3, 4], [2, 3]
# ]))  # 0


# TIME COMPLEXITY:
# O(V + E * alpha(V)) amortized.

# SPACE COMPLEXITY:
# O(V), DSU.
