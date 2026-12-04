# QUESTION:
# Determine whether a binary tree is a valid BST.
#
# Every node in the left subtree must be smaller.
# Every node in the right subtree must be greater.
# Duplicate values are not allowed.

from typing import Optional
import math


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# Maintain a valid range for each node.
# Left subtree gets (lower, current value).
# Right subtree gets (current value, upper).
# A node outside its range invalidates the tree.


def is_valid_bst(root: Optional[TreeNode]) -> bool:

    def validate(
        node: Optional[TreeNode],
        low: float,
        high: float
    ) -> bool:

        if node is None:
            return True

        if not (low < node.val < high):
            return False

        return (
            validate(node.left, low, node.val)
            and validate(node.right, node.val, high)
        )

    return validate(root, -math.inf, math.inf)


# CODE:
# root = TreeNode(2)
# root.left = TreeNode(1)
# root.right = TreeNode(3)
# print(is_valid_bst(root))  # True
#
# root = TreeNode(5)
# root.left = TreeNode(1)
# root.right = TreeNode(4)
# root.right.left = TreeNode(3)
# root.right.right = TreeNode(6)
# print(is_valid_bst(root))  # False

# TIME COMPLEXITY:
# O(N), every node is visited at most once.

# SPACE COMPLEXITY:
# O(H), recursion stack.
