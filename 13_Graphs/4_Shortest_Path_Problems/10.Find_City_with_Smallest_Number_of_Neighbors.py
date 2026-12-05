# QUESTION:
# Given n cities and weighted undirected edges,
# find the city that can reach the fewest other cities
# within distance_threshold.
#
# If multiple cities have the same minimum count,
# return the city with the greatest index.


import heapq


# APPROACH:
# Run Dijkstra from every city.
# Count other cities whose shortest distance is within
# the threshold.
# Choose the city with the smallest count.
# Use the greatest index to break ties.


def find_the_city(
    n: int,
    edges: list[list[int]],
    distance_threshold: int
) -> int:

    adj = [[] for _ in range(n)]

    for u, v, weight in edges:
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("Invalid edge endpoint")

        if weight < 0:
            raise ValueError("Dijkstra requires non-negative weights")

        adj[u].append((v, weight))
        adj[v].append((u, weight))

    def dijkstra(src: int) -> list[float]:
        distance = [float("inf")] * n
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

    answer = -1
    minimum_count = float("inf")

    for city in range(n):
        distance = dijkstra(city)

        count = sum(
            1
            for other in range(n)
            if other != city
            and distance[other] <= distance_threshold
        )

        if count <= minimum_count:
            minimum_count = count
            answer = city

    return answer


# CODE:
# n = 4
# edges = [
#     [0, 1, 3],
#     [1, 2, 1],
#     [1, 3, 4],
#     [2, 3, 1]
# ]
# print(find_the_city(n, edges, 4))  # 3


# TIME COMPLEXITY:
# O(V * (V + E) * log V), running Dijkstra from every city.

# SPACE COMPLEXITY:
# O(V + E), adjacency list, distance array and heap.
