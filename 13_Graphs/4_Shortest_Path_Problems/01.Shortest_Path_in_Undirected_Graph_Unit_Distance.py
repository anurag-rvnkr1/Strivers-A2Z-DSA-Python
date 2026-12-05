# QUESTION:
# Given an undirected graph where every edge has weight 1,
# find the shortest distance from source to every vertex.
# Return -1 for unreachable vertices.


from collections import deque


# APPROACH:
# Use BFS because every edge has equal weight.
# The first time a vertex is visited gives its shortest distance.


def shortest_path(
    edges: list[list[int]],
    n: int,
    m: int,
    src: int
) -> list[int]:

    if not 0 <= src < n:
        raise ValueError("Invalid source vertex")

    if m != len(edges):
        raise ValueError("M must equal the number of edges")

    adj = [[] for _ in range(n)]

    for u, v in edges:
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("Vertex index out of range")

        adj[u].append(v)
        adj[v].append(u)

    distance = [-1] * n
    distance[src] = 0

    queue = deque([src])

    while queue:
        node = queue.popleft()

        for neighbor in adj[node]:
            if distance[neighbor] == -1:
                distance[neighbor] = distance[node] + 1
                queue.append(neighbor)

    return distance


# CODE:
# edges = [[0, 1], [0, 3], [1, 2], [3, 4]]
# print(shortest_path(edges, 5, 4, 0))
# [0, 1, 2, 1, 2]
#
# edges = [[0, 1], [2, 3]]
# print(shortest_path(edges, 4, 2, 0))
# [0, 1, -1, -1]


# TIME COMPLEXITY:
# O(V + E)

# SPACE COMPLEXITY:
# O(V + E), including adjacency list and BFS queue.
