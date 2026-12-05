# QUESTION:
# Given a directed graph with V vertices and E edges,
# determine whether it contains a directed cycle.
#
# Input edges are represented as [u, v], meaning u -> v.


# APPROACH:
# Use DFS with three states:
#
# 0 = unvisited
# 1 = currently in the DFS recursion path
# 2 = fully processed
#
# If DFS reaches a node with state 1, a back edge exists
# and the graph contains a directed cycle.
#
# A node with state 2 is already completely processed
# and does not imply a cycle.


def is_cyclic(
    V: int,
    edges: list[list[int]]
) -> bool:

    adj = [[] for _ in range(V)]

    for edge in edges:
        if len(edge) != 2:
            raise ValueError("Every edge must contain two vertices")

        u, v = edge

        if not (0 <= u < V and 0 <= v < V):
            raise ValueError("Vertex index out of range")

        adj[u].append(v)

    state = [0] * V

    def dfs(node: int) -> bool:
        state[node] = 1

        for neighbor in adj[node]:
            if state[neighbor] == 1:
                return True

            if state[neighbor] == 0 and dfs(neighbor):
                return True

        state[node] = 2
        return False

    for node in range(V):
        if state[node] == 0:
            if dfs(node):
                return True

    return False


# CODE:
# V = 4
# edges = [[0, 1], [1, 2], [2, 3]]
# print(is_cyclic(V, edges))  # False
#
# V = 3
# edges = [[0, 1], [1, 2], [2, 0]]
# print(is_cyclic(V, edges))  # True
#
# V = 4
# edges = [[0, 1], [2, 3], [3, 2]]
# print(is_cyclic(V, edges))  # True


# TIME COMPLEXITY:
# O(V + E), each vertex and edge is processed at most once.

# SPACE COMPLEXITY:
# O(V + E), adjacency list, state array and DFS recursion stack.
