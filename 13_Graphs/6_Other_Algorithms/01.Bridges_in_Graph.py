
# QUESTION:
# Find all bridges (critical connections) in an undirected graph.
#
# APPROACH:
# Tarjan's algorithm using DFS discovery times and low-link values.
#
# An edge (u, v) is a bridge if:
#     low[v] > tin[u]
#
# tin[u] = DFS discovery time of node u.
# low[u] = Earliest discovery time reachable from u using
#          tree edges followed by at most one back edge.

from typing import List


def critical_connections(
    n: int,
    connections: List[List[int]]
) -> List[List[int]]:

    adj = [[] for _ in range(n)]

    for u, v in connections:
        adj[u].append(v)
        adj[v].append(u)

    tin = [-1] * n
    low = [-1] * n
    bridges = []
    timer = 0

    def dfs(node: int, parent_edge: int) -> None:
        nonlocal timer

        tin[node] = low[node] = timer
        timer += 1

        for neighbor, edge_id in adj[node]:

            if edge_id == parent_edge:
                continue

            if tin[neighbor] != -1:
                # Back edge: use the neighbor's discovery time.
                low[node] = min(low[node], tin[neighbor])

            else:
                dfs(neighbor, edge_id)

                low[node] = min(low[node], low[neighbor])

                # No back edge connects this subtree to an
                # ancestor of node, so this edge is a bridge.
                if low[neighbor] > tin[node]:
                    bridges.append([node, neighbor])

    # Process every connected component.
    for node in range(n):
        if tin[node] == -1:
            dfs(node, -1)

    return bridges


# CODE:
if __name__ == "__main__":
    n = 4
    connections = [
        [0, 1],
        [1, 2],
        [2, 0],
        [1, 3]
    ]

    print(critical_connections(n, connections))
    # Expected output: [[1, 3]] (or equivalent orientation)


# TIME COMPLEXITY:
# O(V + E), where V = vertices and E = edges.
#
# SPACE COMPLEXITY:
# O(V + E) for adjacency list, DFS arrays and recursion stack.
