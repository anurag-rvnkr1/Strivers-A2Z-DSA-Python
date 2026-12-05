# QUESTION:
# Given a weighted directed graph and source S,
# find shortest distances from S to every vertex.
#
# If a reachable negative-weight cycle exists,
# return [-1].


def bellman_ford(
    V: int,
    edges: list[list[int]],
    S: int
) -> list[int]:

    if not 0 <= S < V:
        raise ValueError("Invalid source vertex")

    INF = float("inf")
    distance = [INF] * V
    distance[S] = 0

    # Relax all edges V - 1 times.
    for _ in range(V - 1):
        updated = False

        for u, v, weight in edges:
            if not (0 <= u < V and 0 <= v < V):
                raise ValueError("Invalid edge endpoint")

            if distance[u] != INF:
                new_distance = distance[u] + weight

                if new_distance < distance[v]:
                    distance[v] = new_distance
                    updated = True

        if not updated:
            break

    # Check for a reachable negative cycle.
    for u, v, weight in edges:
        if (
            distance[u] != INF
            and distance[u] + weight < distance[v]
        ):
            return [-1]

    return [
        -1 if value == INF else int(value)
        for value in distance
    ]


# CODE:
# edges = [
#     [0, 1, 5],
#     [1, 0, 3],
#     [1, 2, -1],
#     [2, 0, 1]
# ]
# print(bellman_ford(3, edges, 2))  # [1, 6, 0]
#
# edges = [
#     [0, 1, 1],
#     [1, 2, -1],
#     [2, 1, -1]
# ]
# print(bellman_ford(3, edges, 0))  # [-1]


# TIME COMPLEXITY:
# O(V * E)

# SPACE COMPLEXITY:
# O(V), distance array.
