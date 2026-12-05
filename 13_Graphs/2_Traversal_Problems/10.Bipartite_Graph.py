# QUESTION:
# Given an undirected graph, determine whether it is bipartite.
#
# A graph is bipartite if its vertices can be colored
# using two colors such that no adjacent vertices
# have the same color.


from collections import deque


# APPROACH:
# Use BFS coloring.
# Assign color 0 to the starting vertex.
# Every uncolored neighbor receives the opposite color.
# If two adjacent vertices have the same color,
# the graph is not bipartite.
# Check all connected components.


def is_bipartite(graph: list[list[int]]) -> bool:
    n = len(graph)
    color = [-1] * n

    for start in range(n):
        if color[start] != -1:
            continue

        queue = deque([start])
        color[start] = 0

        while queue:
            node = queue.popleft()

            for neighbor in graph[node]:
                if not (0 <= neighbor < n):
                    raise ValueError("Neighbor index out of range")

                if color[neighbor] == -1:
                    color[neighbor] = 1 - color[node]
                    queue.append(neighbor)

                elif color[neighbor] == color[node]:
                    return False

    return True


# CODE:
# graph = [
#     [1, 3],
#     [0, 2],
#     [1, 3],
#     [0, 2]
# ]
# print(is_bipartite(graph))  # True
#
# graph = [
#     [1, 2, 3],
#     [0, 2],
#     [0, 1, 3],
#     [0, 2]
# ]
# print(is_bipartite(graph))  # False


# TIME COMPLEXITY:
# O(V + E), every vertex and edge is checked a constant
# number of times.

# SPACE COMPLEXITY:
# O(V), color array and BFS queue.
