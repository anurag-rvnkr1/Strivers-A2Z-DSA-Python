# QUESTION:
# Given a weighted directed graph as an adjacency matrix,
# find shortest distances between every pair of vertices.
#
# Matrix[i][j] = -1 means no direct edge exists.


def shortest_distance(matrix: list[list[int]]) -> None:
    n = len(matrix)

    if any(len(row) != n for row in matrix):
        raise ValueError("Matrix must be square")

    INF = float("inf")

    # Convert missing edges to infinity.
    for i in range(n):
        for j in range(n):
            if matrix[i][j] == -1:
                matrix[i][j] = INF

        matrix[i][i] = 0

    # Floyd-Warshall dynamic programming.
    for k in range(n):
        for i in range(n):
            if matrix[i][k] == INF:
                continue

            for j in range(n):
                if matrix[k][j] == INF:
                    continue

                matrix[i][j] = min(
                    matrix[i][j],
                    matrix[i][k] + matrix[k][j]
                )

    # Restore unreachable pairs.
    for i in range(n):
        for j in range(n):
            if matrix[i][j] == INF:
                matrix[i][j] = -1

    # The input matrix is modified in place.


# CODE:
# matrix = [
#     [0, 25],
#     [-1, 0]
# ]
# shortest_distance(matrix)
# print(matrix)
# [[0, 25], [-1, 0]]
#
# matrix = [
#     [0, 3, -1],
#     [-1, 0, 2],
#     [1, -1, 0]
# ]
# shortest_distance(matrix)
# print(matrix)
# [[0, 3, 5], [3, 0, 2], [1, 4, 0]]


# TIME COMPLEXITY:
# O(V^3)

# SPACE COMPLEXITY:
# O(1) auxiliary space, modifying the input matrix.
