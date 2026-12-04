# QUESTION:
# Count the number of nodes in a complete binary tree
# in better than O(N) time.

from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# Calculate the leftmost height and rightmost height.
# If they are equal, the subtree is perfect.
# Otherwise recursively count the left and right subtrees.


def count_nodes(root: Optional[TreeNode]) -> int:

    def left_height(node: Optional[TreeNode]) -> int:
        height = 0

        while node:
            height += 1
            node = node.left

        return height

    def right_height(node: Optional[TreeNode]) -> int:
        height = 0

        while node:
            height += 1
            node = node.right

        return height

    if root is None:
        return 0

    left = left_height(root)
    right = right_height(root)

    if left == right:
        return (1 << left) - 1

    return (
        1
        + count_nodes(root.left)
        + count_nodes(root.right)
    )


# CODE:
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.right = TreeNode(3)
# root.left.left = TreeNode(4)
# root.left.right = TreeNode(5)
# root.right.left = TreeNode(6)
# print(count_nodes(root))  # 6

# TIME COMPLEXITY:
# O(log^2 N) for a complete binary tree.

# SPACE COMPLEXITY:
# O(log N) recursion stack.
