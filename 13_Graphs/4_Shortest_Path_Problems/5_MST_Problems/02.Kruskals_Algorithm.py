# QUESTION:
# Given a weighted, undirected and connected graph,
# find the total weight of its Minimum Spanning Tree.


# APPROACH:
# Sort all edges by increasing weight.
# Use DSU to determine whether an edge connects
# two different components.
# If it does, include it in the MST.
# Stop after selecting n - 1 edges.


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


def kruskals_algorithm(
    n: int,
    edges: list[list[int]]
) -> int:

    if n == 0:
        return 0

    dsu = DisjointSet(n)
    mst_weight = 0
    selected_edges = 0

    sorted_edges = sorted(edges, key=lambda edge: edge[2])

    for u, v, weight in sorted_edges:
        if dsu.union(u, v):
            mst_weight += weight
            selected_edges += 1

            if selected_edges == n - 1:
                break

    if selected_edges != n - 1:
        raise ValueError("Graph is disconnected; no spanning tree exists")

    return mst_weight


# CODE:
# n = 3
# edges = [
#     [0, 1, 5],
#     [1, 2, 3],
#     [0, 2, 1]
# ]
# print(kruskals_algorithm(n, edges))  # 4


# TIME COMPLEXITY:
# O(E log E), sorting dominates.

# SPACE COMPLEXITY:
# O(V + E), DSU and sorted edge list.
