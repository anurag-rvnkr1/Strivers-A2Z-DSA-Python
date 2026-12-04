# QUESTION:
# Given the root of a Binary Search Tree,
# find and return its minimum value.

from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# The minimum value in a BST is at its leftmost node.
# Keep moving to the left until no left child exists.


def min_value(root: Optional[TreeNode]) -> Optional[int]:
    if root is None:
        return None

    while root.left:
        root = root.left

    return root.val


# CODE:
# root = TreeNode(8)
# root.left = TreeNode(5)
# root.left.left = TreeNode(3)
# root.left.right = TreeNode(6)
#
# print(min_value(root))  # 3
# print(min_value(None))  # None

# TIME COMPLEXITY:
# O(H), where H is the height of the BST.
# Balanced BST: O(log N)
# Worst case: O(N)

# SPACE COMPLEXITY:
# O(1), iterative solution.
