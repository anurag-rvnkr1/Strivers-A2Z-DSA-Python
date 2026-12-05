# QUESTION:
# Given a directed graph, find all eventual safe nodes.
#
# A node is safe if every possible path starting from it
# eventually reaches a terminal node.
#
# Return safe nodes in ascending order.


from collections import deque


# APPROACH:
# Build the reversed graph.
# Calculate the original outdegree of every node.
#
# Terminal nodes have outdegree 0.
# Add them to the queue.
#
# Process terminal nodes and reduce the outdegree
# of their predecessor nodes in the reversed graph.
#
# When a predecessor's outdegree becomes 0,
# it is also safe.


def eventual_safe_nodes(graph: list[list[int]]) -> list[int]:
    n = len(graph)

    reverse_graph = [[] for _ in range(n)]
    outdegree = [0] * n

    for node in range(n):
        outdegree[node] = len(graph[node])

        for neighbor in graph[node]:
            reverse_graph[neighbor].append(node)

    queue = deque(
        node for node in range(n)
        if outdegree[node] == 0
    )

    safe = []

    while queue:
        node = queue.popleft()
        safe.append(node)

        for predecessor in reverse_graph[node]:
            outdegree[predecessor] -= 1

            if outdegree[predecessor] == 0:
                queue.append(predecessor)

    return sorted(safe)


# CODE:
# graph = [
#     [1, 2],
#     [2, 3],
#     [5],
#     [0],
#     [5],
#     [],
#     []
# ]
# print(eventual_safe_nodes(graph))  # [2, 4, 5, 6]


# TIME COMPLEXITY:
# O(V + E), plus O(V log V) for sorting the answer.

# SPACE COMPLEXITY:
# O(V + E), reversed graph, outdegree array and queue.
