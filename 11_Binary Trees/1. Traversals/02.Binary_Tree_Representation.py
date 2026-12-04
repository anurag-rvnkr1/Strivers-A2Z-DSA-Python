# QUESTION:
# Given an array representing a binary tree in level-order
# representation, construct the binary tree.
#
# Example:
# nodes = [1, 2, 3, 4, 5, 6, 7]
#
# Tree:
#          1
#        /   \
#       2     3
#      / \   / \
#     4   5 6   7
#
# APPROACH:
# For an element at index i:
# Left child  = 2*i + 1
# Right child = 2*i + 2
#
# Recursively construct the left and right subtrees.
#
# This version supports None entries for missing nodes.


class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def build_tree(values: list[int | None]) -> TreeNode | None:

    def build(index: int) -> TreeNode | None:
        if index >= len(values) or values[index] is None:
            return None

        node = TreeNode(values[index])

        node.left = build(2 * index + 1)
        node.right = build(2 * index + 2)

        return node

    return build(0)


# CODE:
# root = build_tree([1, 2, 3, 4, 5, 6, 7])
#
# print(root.val)         # 1
# print(root.left.val)    # 2
# print(root.right.val)   # 3
# print(root.left.left.val)  # 4
#
# root = build_tree([1, None, 2, 3])
# This array uses positional heap-style indexing:
# root.right.left = 3


# TIME COMPLEXITY = O(N)
# Each array position is checked at most once.
#
# SPACE COMPLEXITY = O(H)
# Recursive call stack, where H is tree height.
# Tree nodes themselves require O(N) storage.
