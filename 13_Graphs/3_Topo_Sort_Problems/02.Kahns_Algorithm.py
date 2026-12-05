# QUESTION:
# Given a directed graph, determine whether it contains
# a cycle using Kahn's topological sorting algorithm.


from collections import deque


# APPROACH:
# Calculate indegree of every vertex.
# Add all vertices with indegree 0 to the queue.
# Remove vertices one by one and reduce neighbor indegrees.
#
# If all V vertices are processed, the graph is acyclic.
# Otherwise, the graph contains a cycle.


def is_cyclic(V: int, adj: list[list[int]]) -> bool:
    if len(adj) != V:
        raise ValueError("Adjacency list size must equal V")

    indegree = [0] * V

    for node in range(V):
        for neighbor in adj[node]:
            indegree[neighbor] += 1

    queue = deque(
        node for node in range(V)
        if indegree[node] == 0
    )

    processed = 0

    while queue:
        node = queue.popleft()
        processed += 1

        for neighbor in adj[node]:
            indegree[neighbor] -= 1

            if indegree[neighbor] == 0:
                queue.append(neighbor)

    return processed != V


# CODE:
# adj = [
#     [1],
#     [2],
#     [3],
#     []
# ]
# print(is_cyclic(4, adj))  # False
#
# adj = [
#     [1],
#     [2],
#     [0]
# ]
# print(is_cyclic(3, adj))  # True


# TIME COMPLEXITY:
# O(V + E).

# SPACE COMPLEXITY:
# O(V), indegree array and queue.
