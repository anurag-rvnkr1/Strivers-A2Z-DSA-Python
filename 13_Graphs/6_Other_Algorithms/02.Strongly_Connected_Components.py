
# QUESTION:
# Count the number of strongly connected components in a
# directed graph.
#
# APPROACH:
# Kosaraju's algorithm uses two DFS passes:
#
# 1. First DFS: Store vertices in finishing-time order.
# 2. Reverse the graph: Reverse every directed edge.
# 3. Second DFS: Process vertices in decreasing finishing time.
# 4. Each new DFS traversal identifies one SCC.

from typing import List


def kosaraju(V: int, adj: List[List[int]]) -> int:

    visited = [False] * V
    finish_order = []

    # First DFS: Record finishing order.
    def dfs1(node: int) -> None:
        visited[node] = True

        for neighbor in adj[node]:
            if not visited[neighbor]:
                dfs1(neighbor)

        finish_order.append(node)

    for node in range(V):
        if not visited[node]:
            dfs1(node)

    # Construct the reversed graph.
    reverse_adj = [[] for _ in range(V)]

    for node in range(V):
        for neighbor in adj[node]:
            reverse_adj[neighbor].append(node)

    # Second DFS: Explore SCCs in reverse finishing order.
    visited = [False] * V
    scc_count = 0

    def dfs2(node: int) -> None:
        visited[node] = True

        for neighbor in reverse_adj[node]:
            if not visited[neighbor]:
                dfs2(neighbor)

    while finish_order:
        node = finish_order.pop()

        if not visited[node]:
            dfs2(node)
            scc_count += 1

    return scc_count


# CODE:
if __name__ == "__main__":
    V = 5

    adj = [
        [2, 3],  # 0 -> 2, 0 -> 3
        [0],     # 1 -> 0
        [1],     # 2 -> 1
        [4],     # 3 -> 4
        []       # 4 has no outgoing edges
    ]

    print(kosaraju(V, adj))
    # Expected output: 3


# TIME COMPLEXITY:
# O(V + E), where V = vertices and E = directed edges.
#
# SPACE COMPLEXITY:
# O(V + E) for the reversed graph, visited array,
# finishing order and recursion stack.
