# QUESTION:
# Given a weighted Directed Acyclic Graph (DAG),
# find shortest distances from source vertex 0.
# Return -1 for unreachable vertices.


# APPROACH:
# 1. Build the weighted adjacency list.
# 2. Find topological ordering using DFS.
# 3. Initialize distance[0] = 0 and other distances = infinity.
# 4. Relax outgoing edges in topological order.
#
# DAG shortest paths can support negative edge weights.


def shortest_path_dag(
    n: int,
    m: int,
    edges: list[list[int]]
) -> list[int]:

    if m != len(edges):
        raise ValueError("M must equal the number of edges")

    adj = [[] for _ in range(n)]

    for u, v, weight in edges:
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("Vertex index out of range")

        adj[u].append((v, weight))

    visited = [False] * n
    topo = []

    def dfs(node: int) -> None:
        visited[node] = True

        for neighbor, _ in adj[node]:
            if not visited[neighbor]:
                dfs(neighbor)

        topo.append(node)

    for node in range(n):
        if not visited[node]:
            dfs(node)

    topo.reverse()

    INF = float("inf")
    distance = [INF] * n

    if n == 0:
        return []

    distance[0] = 0

    for node in topo:
        if distance[node] == INF:
            continue

        for neighbor, weight in adj[node]:
            new_distance = distance[node] + weight

            if new_distance < distance[neighbor]:
                distance[neighbor] = new_distance

    return [
        -1 if value == INF else value
        for value in distance
    ]


# CODE:
# n = 6
# edges = [
#     [0, 1, 2],
#     [0, 4, 1],
#     [1, 2, 3],
#     [4, 2, 2],
#     [4, 5, 4],
#     [2, 3, 6],
#     [5, 3, 1]
# ]
# print(shortest_path_dag(n, len(edges), edges))
# [0, 2, 3, 6, 1, 5]


# TIME COMPLEXITY:
# O(V + E)

# SPACE COMPLEXITY:
# O(V + E), adjacency list, topological order and DFS stack.
