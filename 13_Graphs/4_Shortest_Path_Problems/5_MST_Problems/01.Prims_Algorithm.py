# QUESTION:
# Given a weighted, undirected and connected graph,
# find the sum of weights of its Minimum Spanning Tree (MST).


import heapq


# APPROACH:
# Start from vertex 0.
# Always select the minimum-weight edge connecting
# a visited vertex to an unvisited vertex.
# Add that edge's weight to the MST total.
# Continue until all vertices are included.


def prims_algorithm(
    n: int,
    edges: list[list[int]]
) -> int:

    if n == 0:
        return 0

    adj = [[] for _ in range(n)]

    for u, v, weight in edges:
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("Invalid vertex")

        adj[u].append((weight, v))
        adj[v].append((weight, u))

    visited = [False] * n
    heap = [(0, 0)]

    mst_weight = 0
    visited_count = 0

    while heap:
        weight, node = heapq.heappop(heap)

        if visited[node]:
            continue

        visited[node] = True
        visited_count += 1
        mst_weight += weight

        for edge_weight, neighbor in adj[node]:
            if not visited[neighbor]:
                heapq.heappush(
                    heap,
                    (edge_weight, neighbor)
                )

    if visited_count != n:
        raise ValueError("Graph is disconnected; no spanning tree exists")

    return mst_weight


# CODE:
# n = 3
# edges = [
#     [0, 1, 5],
#     [1, 2, 3],
#     [0, 2, 1]
# ]
# print(prims_algorithm(n, edges))  # 4
#
# n = 4
# edges = [
#     [0, 1, 1],
#     [1, 2, 2],
#     [2, 3, 3],
#     [0, 3, 10]
# ]
# print(prims_algorithm(n, edges))  # 6


# TIME COMPLEXITY:
# O(E log V), using an adjacency list and min-heap.

# SPACE COMPLEXITY:
# O(V + E), adjacency list, visited array and heap.
