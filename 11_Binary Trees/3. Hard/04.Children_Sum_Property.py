# QUESTION:
# Check whether every non-leaf node has a value equal to
# the sum of its left and right children's values.
# Empty trees and leaf nodes satisfy the property.

from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# Use postorder traversal.
# Return the sum of a valid subtree.
# Return None when a subtree violates the property.


def is_children_sum_property(
    root: Optional[TreeNode]
) -> bool:

    def check(node: Optional[TreeNode]) -> Optional[int]:
        if node is None:
            return 0

        if node.left is None and node.right is None:
            return node.val

        left_sum = check(node.left)
        right_sum = check(node.right)

        if left_sum is None or right_sum is None:
            return None

        if node.val != left_sum + right_sum:
            return None

        return node.val + left_sum + right_sum

    return check(root) is not None


# CODE:
# root = TreeNode(10)
# root.left = TreeNode(8)
# root.right = TreeNode(2)
# root.left.left = TreeNode(3)
# root.left.right = TreeNode(5)
# print(is_children_sum_property(root))  # True

# TIME COMPLEXITY:
# O(N), each node is visited once.

# SPACE COMPLEXITY:
# O(H), recursion stack.
