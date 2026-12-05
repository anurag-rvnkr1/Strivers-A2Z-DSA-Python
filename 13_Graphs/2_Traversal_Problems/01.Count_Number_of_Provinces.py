# QUESTION:
# Given an n x n adjacency matrix is_connected,
# find the number of provinces.
#
# A province is a group of directly or indirectly
# connected cities.


# APPROACH:
# Convert the adjacency matrix into an adjacency list.
# Run DFS from every unvisited vertex.
# Every new DFS traversal represents one province.


def find_circle_num(is_connected: list[list[int]]) -> int:
    n = len(is_connected)

    if any(len(row) != n for row in is_connected):
        raise ValueError("Adjacency matrix must be square")

    adj = [[] for _ in range(n)]

    for i in range(n):
        for j in range(n):
            if is_connected[i][j] == 1:
                adj[i].append(j)

    visited = [False] * n

    def dfs(node: int) -> None:
        visited[node] = True

        for neighbor in adj[node]:
            if not visited[neighbor]:
                dfs(neighbor)

    provinces = 0

    for node in range(n):
        if not visited[node]:
            provinces += 1
            dfs(node)

    return provinces


# CODE:
# matrix = [
#     [1, 1, 0],
#     [1, 1, 0],
#     [0, 0, 1]
# ]
# print(find_circle_num(matrix))  # 2
#
# matrix = [
#     [1, 0, 0],
#     [0, 1, 0],
#     [0, 0, 1]
# ]
# print(find_circle_num(matrix))  # 3


# TIME COMPLEXITY:
# O(N^2), to scan the adjacency matrix.
# DFS over the generated graph: O(V + E).

# SPACE COMPLEXITY:
# O(V + E), adjacency list, visited array and DFS stack.
