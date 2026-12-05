# QUESTION:
# Given an adjacency matrix representing an undirected graph,
# return its adjacency list.
#
# Each adjacency list must contain the vertex itself
# at the first position, followed by its adjacent vertices.

from typing import List


# APPROACH:
# Create an empty adjacency list for every vertex.
# Add the vertex itself as the first element.
# For every edge (u, v), add:
# v to adj[u]
# u to adj[v]


def graph_representation(
    n: int,
    edges: List[List[int]]
) -> List[List[int]]:

    adj = [[] for _ in range(n)]

    for vertex in range(n):
        adj[vertex].append(vertex)

    for edge in edges:
        if len(edge) != 2:
            raise ValueError("Every edge must contain two vertices")

        u, v = edge

        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("Vertex index out of range")

        adj[u].append(v)
        adj[v].append(u)

    return adj


# CODE:
# n = 4
# edges = [[0, 1], [0, 2], [1, 2], [2, 3]]
#
# print(graph_representation(n, edges))
# [
#     [0, 1, 2],
#     [1, 0, 2],
#     [2, 0, 1, 3],
#     [3, 2]
# ]


# TIME COMPLEXITY:
# O(V + E), initializing vertices and processing edges.

# SPACE COMPLEXITY:
# O(V + E), adjacency list storage.
