# QUESTION:
# Count the number of possible undirected simple graphs
# that can be formed using n labelled vertices.
#
# Self-loops and multiple edges are not allowed.

# APPROACH:
# For an undirected graph with n vertices:
# Maximum possible edges = n * (n - 1) // 2
#
# Each possible edge has two choices:
# 1. Present
# 2. Absent
#
# Therefore, total graphs = 2 ^ number_of_edges


def counting_graphs(n: int) -> int:
    if n < 0:
        raise ValueError("Number of vertices cannot be negative")

    edges = n * (n - 1) // 2
    return 1 << edges


# CODE:
# print(counting_graphs(0))  # 1
# print(counting_graphs(1))  # 1
# print(counting_graphs(2))  # 2
# print(counting_graphs(3))  # 8
# print(counting_graphs(4))  # 64
# print(counting_graphs(5))  # 1024

# TIME COMPLEXITY:
# O(1) arithmetic operations.

# SPACE COMPLEXITY:
# O(1) auxiliary space.
