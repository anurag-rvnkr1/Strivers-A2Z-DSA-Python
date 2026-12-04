# QUESTION:
# Given an integer N, find the maximum number of nodes
# possible at level N of a binary tree.
#
# Assumption:
# The root is at level 1.
#
# Example:
# N = 1 -> 1
# N = 2 -> 2
# N = 3 -> 4
# N = 4 -> 8
#
# APPROACH:
# In a binary tree, every node can have at most two children.
#
# Maximum nodes at level N = 2^(N-1)
#
# This maximum is achieved by a perfect binary tree.


def number_of_nodes(n: int) -> int:
    if n < 1:
        return 0

    return 2 ** (n - 1)


# CODE:
# print(number_of_nodes(1))  # 1
# print(number_of_nodes(2))  # 2
# print(number_of_nodes(3))  # 4
# print(number_of_nodes(4))  # 8


# TIME COMPLEXITY = O(1)
# One exponentiation operation.
#
# SPACE COMPLEXITY = O(1)
# Constant auxiliary space.
