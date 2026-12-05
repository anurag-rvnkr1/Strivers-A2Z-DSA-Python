# QUESTION:
# Given a Directed Acyclic Graph (DAG), find a topological
# ordering of its vertices.
#
# For every directed edge u -> v, u must appear before v.


# APPROACH:
# Use DFS with three states:
# 0 = unvisited
# 1 = currently in the recursion path
# 2 = fully processed
#
# Append nodes after exploring their neighbors.
# Reverse the finishing order to get topological order.
# Detect cycles because topological ordering exists only for DAGs.


def topological_sort(
    V: int,
    edges: list[list[int]]
) -> list[int]:

    adj = [[] for _ in range(V)]

    for u, v in edges:
        if not (0 <= u < V and 0 <= v < V):
            raise ValueError("Vertex index out of range")
        adj[u].append(v)

    state = [0] * V
    order = []

    def dfs(node: int) -> bool:
        state[node] = 1

        for neighbor in adj[node]:
            if state[neighbor] == 1:
                return False

            if state[neighbor] == 0:
                if not dfs(neighbor):
                    return False

        state[node] = 2
        order.append(node)
        return True

    for node in range(V):
        if state[node] == 0:
            if not dfs(node):
                return []

    order.reverse()
    return order


# CODE:
# V = 6
# edges = [
#     [5, 0],
#     [5, 2],
#     [4, 0],
#     [4, 1],
#     [2, 3],
#     [3, 1]
# ]
# print(topological_sort(V, edges))
# One valid answer: [5, 4, 2, 3, 1, 0]


# TIME COMPLEXITY:
# O(V + E), each vertex and edge is processed once.

# SPACE COMPLEXITY:
# O(V + E), adjacency list, state array and recursion stack.
