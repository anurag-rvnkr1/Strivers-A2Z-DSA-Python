# QUESTION:
# Given an undirected graph represented as an adjacency list,
# determine whether the graph contains a cycle.


from collections import deque


# APPROACH:
# Use BFS with parent tracking.
# If a visited neighbor is not the current node's parent,
# a cycle exists.
# Check every component because the graph may be disconnected.


def is_cycle(V: int, adj: list[list[int]]) -> bool:
    if len(adj) != V:
        raise ValueError("Adjacency list size must equal V")

    visited = [False] * V

    for start in range(V):
        if visited[start]:
            continue

        queue = deque([(start, -1)])
        visited[start] = True

        while queue:
            node, parent = queue.popleft()

            for neighbor in adj[node]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append((neighbor, node))

                elif neighbor != parent:
                    return True

    return False


# CODE:
# V = 5
# adj = [
#     [1],
#     [0, 2],
#     [1, 3],
#     [2, 4],
#     [3]
# ]
# print(is_cycle(V, adj))  # False
#
# V = 3
# adj = [
#     [1, 2],
#     [0, 2],
#     [0, 1]
# ]
# print(is_cycle(V, adj))  # True


# TIME COMPLEXITY:
# O(V + E), each vertex and edge is processed a constant
# number of times.

# SPACE COMPLEXITY:
# O(V), visited array and BFS queue.
