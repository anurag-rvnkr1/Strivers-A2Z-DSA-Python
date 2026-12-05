# QUESTION:
# Given a weighted graph with non-negative edge weights
# and a source vertex, find shortest distances to all vertices.


import heapq


# APPROACH:
# Use a min-heap to repeatedly process the vertex
# with the smallest known distance.
#
# Relax every outgoing edge.
# Ignore stale heap entries whose distance is no longer current.


def dijkstra(
    n: int,
    adj: list[list[list[int]]],
    src: int
) -> list[float]:

    if len(adj) != n or not 0 <= src < n:
        raise ValueError("Invalid graph or source")

    for neighbors in adj:
        for v, weight in neighbors:
            if not 0 <= v < n:
                raise ValueError("Vertex index out of range")
            if weight < 0:
                raise ValueError("Dijkstra requires non-negative weights")

    INF = float("inf")
    distance = [INF] * n

    distance[src] = 0
    heap = [(0, src)]

    while heap:
        current_distance, node = heapq.heappop(heap)

        if current_distance != distance[node]:
            continue

        for neighbor, weight in adj[node]:
            new_distance = current_distance + weight

            if new_distance < distance[neighbor]:
                distance[neighbor] = new_distance
                heapq.heappush(heap, (new_distance, neighbor))

    return distance


# CODE:
# n = 5
# adj = [
#     [[1, 2], [2, 4]],
#     [[0, 2], [2, 1], [3, 7]],
#     [[0, 4], [1, 1], [4, 3]],
#     [[1, 7], [4, 1]],
#     [[2, 3], [3, 1]]
# ]
# print(dijkstra(n, adj, 0))
# [0, 2, 3, 7, 6]


# TIME COMPLEXITY:
# O((V + E) log V)

# SPACE COMPLEXITY:
# O(V + E), including graph storage and heap.
