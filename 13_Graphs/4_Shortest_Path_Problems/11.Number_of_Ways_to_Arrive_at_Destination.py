# QUESTION:
# Given n intersections and bidirectional weighted roads,
# count the number of shortest paths from node 0 to node n-1.
#
# Return the answer modulo 10^9 + 7.


import heapq


# APPROACH:
# Use Dijkstra with two arrays:
# distance[node] = shortest known distance to node.
# ways[node] = number of shortest paths to node.
#
# If a shorter path is found:
# Update distance and copy the number of ways.
#
# If an equal-distance path is found:
# Add the number of ways.


def count_paths(n: int, roads: list[list[int]]) -> int:
    if n <= 0:
        return 0

    MOD = 10**9 + 7

    adj = [[] for _ in range(n)]

    for u, v, time in roads:
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("Invalid road endpoint")

        if time < 0:
            raise ValueError("Road times must be non-negative")

        adj[u].append((v, time))
        adj[v].append((u, time))

    distance = [float("inf")] * n
    ways = [0] * n

    distance[0] = 0
    ways[0] = 1

    heap = [(0, 0)]

    while heap:
        current_distance, node = heapq.heappop(heap)

        if current_distance != distance[node]:
            continue

        for neighbor, weight in adj[node]:
            new_distance = current_distance + weight

            if new_distance < distance[neighbor]:
                distance[neighbor] = new_distance
                ways[neighbor] = ways[node]

                heapq.heappush(
                    heap,
                    (new_distance, neighbor)
                )

            elif new_distance == distance[neighbor]:
                ways[neighbor] = (
                    ways[neighbor] + ways[node]
                ) % MOD

    return ways[n - 1] % MOD


# CODE:
# n = 7
# roads = [
#     [0, 6, 7],
#     [0, 1, 2],
#     [1, 2, 3],
#     [1, 3, 3],
#     [6, 3, 3],
#     [3, 5, 1],
#     [6, 5, 1],
#     [2, 5, 1],
#     [0, 4, 5],
#     [4, 6, 2]
# ]
# print(count_paths(n, roads))  # 4
#
# roads = [[0, 1, 1], [1, 2, 1], [0, 2, 2]]
# print(count_paths(3, roads))  # 2


# TIME COMPLEXITY:
# O((V + E) * log V)

# SPACE COMPLEXITY:
# O(V + E), adjacency list, distance/ways arrays and heap.
