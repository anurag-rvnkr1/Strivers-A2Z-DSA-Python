# QUESTION:
# Given flights [from, to, price], find the cheapest price
# from src to dst using at most k stops.
# Return -1 if no valid route exists.


# APPROACH:
# Use Bellman-Ford style relaxation with a copy of the
# previous distance array for every flight-count iteration.
#
# At most k stops means at most k + 1 edges.
# Each iteration allows one additional edge.


def find_cheapest_price(
    n: int,
    flights: list[list[int]],
    src: int,
    dst: int,
    k: int
) -> int:

    if not (0 <= src < n and 0 <= dst < n):
        raise ValueError("Invalid source or destination")

    INF = float("inf")
    distance = [INF] * n
    distance[src] = 0

    for _ in range(k + 1):
        temp = distance.copy()

        for u, v, price in flights:
            if not (0 <= u < n and 0 <= v < n):
                raise ValueError("Invalid flight endpoint")

            if distance[u] != INF:
                temp[v] = min(temp[v], distance[u] + price)

        distance = temp

    return -1 if distance[dst] == INF else int(distance[dst])


# CODE:
# flights = [
#     [0, 1, 100],
#     [1, 2, 100],
#     [2, 0, 100],
#     [1, 3, 600],
#     [2, 3, 200]
# ]
# print(find_cheapest_price(4, flights, 0, 3, 1))  # 700
# print(find_cheapest_price(4, flights, 0, 3, 2))  # 400


# TIME COMPLEXITY:
# O((K + 1) * E)

# SPACE COMPLEXITY:
# O(V), distance and temporary arrays.
