# QUESTION:
# Two nodes in a BST have had their values swapped by mistake.
# Recover the BST without changing its structure.

from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# An inorder traversal of a valid BST is sorted.
# Find adjacent inorder values that violate sorted order.
# For two swapped nodes:
# - first = previous node at the first violation
# - second = current node at the last violation
# Swap their values.


def recover_tree(root: Optional[TreeNode]) -> None:
    first = None
    second = None
    previous = None

    def inorder(node: Optional[TreeNode]) -> None:
        nonlocal first, second, previous

        if node is None:
            return

        inorder(node.left)

        if previous and previous.val > node.val:
            if first is None:
                first = previous
            second = node

        previous = node

        inorder(node.right)

    inorder(root)

    if first and second:
        first.val, second.val = second.val, first.val


# CODE:
# root = TreeNode(3)
# root.left = TreeNode(1)
# root.right = TreeNode(4)
# root.right.left = TreeNode(2)
#
# # Swap values 3 and 2 (tree is invalid).
# recover_tree(root)
#
# def inorder_values(node):
#     if not node:
#         return []
#     return (
#         inorder_values(node.left)
#         + [node.val]
#         + inorder_values(node.right)
#     )
#
# print(inorder_values(root))  # [1, 2, 3, 4]

# TIME COMPLEXITY:
# O(N), every node is visited once.

# SPACE COMPLEXITY:
# O(H), recursion stack.
