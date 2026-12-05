# QUESTION:
# Given a directed graph represented as an adjacency list,
# perform BFS starting from vertex 0.
#
# Visit all vertices reachable from vertex 0.

from collections import deque
from typing import List


# APPROACH:
# BFS explores a graph level by level.
#
# 1. Start from vertex 0.
# 2. Mark it visited and insert it into the queue.
# 3. Remove the front vertex from the queue.
# 4. Visit all its unvisited neighbours.
# 5. Continue until the queue becomes empty.


def bfs_of_graph(
    V: int,
    adj: List[List[int]]
) -> List[int]:

    if V == 0:
        return []

    if len(adj) != V:
        raise ValueError("Adjacency list size must equal V")

    visited = [False] * V
    answer = []

    queue = deque([0])
    visited[0] = True

    while queue:
        node = queue.popleft()
        answer.append(node)

        for neighbour in adj[node]:
            if not (0 <= neighbour < V):
                raise ValueError("Neighbour index out of range")

            if not visited[neighbour]:
                visited[neighbour] = True
                queue.append(neighbour)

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
# print(bfs_of_graph(V, adj))
# [0, 1, 2, 3, 4]


# TIME COMPLEXITY:
# O(V + E), each reachable vertex and edge is processed
# a constant number of times.

# SPACE COMPLEXITY:
# O(V), visited array and BFS queue.
