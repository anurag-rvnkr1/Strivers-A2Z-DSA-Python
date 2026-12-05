# QUESTION:
# Given a connected undirected graph represented as an
# adjacency list, perform DFS starting from vertex 0.
#
# Visit all vertices reachable from vertex 0.

from typing import List


# APPROACH:
# DFS explores as deeply as possible before backtracking.
#
# 1. Start from vertex 0.
# 2. Mark the current vertex as visited.
# 3. Add it to the traversal result.
# 4. Recursively visit every unvisited neighbour.
# 5. Backtrack when no unvisited neighbours remain.


def dfs_of_graph(
    V: int,
    adj: List[List[int]]
) -> List[int]:

    if V == 0:
        return []

    if len(adj) != V:
        raise ValueError("Adjacency list size must equal V")

    visited = [False] * V
    answer = []

    def dfs(node: int) -> None:
        visited[node] = True
        answer.append(node)

        for neighbour in adj[node]:
            if not (0 <= neighbour < V):
                raise ValueError("Neighbour index out of range")

            if not visited[neighbour]:
                dfs(neighbour)

    dfs(0)

    return answer


# CODE:
# V = 5
# adj = [
#     [1, 2],
#     [0, 3],
#     [0, 4],
#     [1],
#     [2]
# ]
#
# print(dfs_of_graph(V, adj))
# [0, 1, 3, 2, 4]


# TIME COMPLEXITY:
# O(V + E), each reachable vertex and edge is processed
# a constant number of times.

# SPACE COMPLEXITY:
# O(V), visited array and recursion stack.
