# QUESTION:
# Given directed weighted edges [u, v, w],
# find the minimum time for a signal from node k
# to reach every node numbered 1 through n.
# Return -1 if any node is unreachable.


import heapq


# APPROACH:
# Use Dijkstra's algorithm.
# Find the shortest distance from k to every node.
# The answer is the maximum of those shortest distances.


def network_delay_time(
    times: list[list[int]],
    n: int,
    k: int
) -> int:

    if not 1 <= k <= n:
        raise ValueError("Invalid source node")

    adj = [[] for _ in range(n + 1)]

    for u, v, weight in times:
        if not (1 <= u <= n and 1 <= v <= n):
            raise ValueError("Invalid edge endpoint")

        if weight < 0:
            raise ValueError("Dijkstra requires non-negative weights")

        adj[u].append((v, weight))

    distance = [float("inf")] * (n + 1)
    distance[k] = 0

    heap = [(0, k)]

    while heap:
        current_distance, node = heapq.heappop(heap)

        if current_distance != distance[node]:
            continue

        for neighbor, weight in adj[node]:
            new_distance = current_distance + weight

            if new_distance < distance[neighbor]:
                distance[neighbor] = new_distance
                heapq.heappush(heap, (new_distance, neighbor))

    maximum = max(distance[1:])

    return -1 if maximum == float("inf") else int(maximum)


# CODE:
# times = [
#     [2, 1, 1],
#     [2, 3, 1],
#     [3, 4, 1]
# ]
# print(network_delay_time(times, 4, 2))  # 2
#
# print(network_delay_time([[1, 2, 1]], 2, 1))  # 1
# print(network_delay_time([], 2, 1))  # -1


# TIME COMPLEXITY:
# O((V + E) * log V)

# SPACE COMPLEXITY:
# O(V + E), adjacency list and heap.
