# QUESTION:
# Insert a new value into a BST and return the updated root.
# The inserted value is guaranteed not to exist already.

from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# Traverse according to the BST property.
# Insert at the first empty position.
# This iterative version avoids recursion-stack usage.


def insert_into_bst(
    root: Optional[TreeNode],
    val: int
) -> TreeNode:

    new_node = TreeNode(val)

    if root is None:
        return new_node

    current = root

    while True:
        if val < current.val:
            if current.left is None:
                current.left = new_node
                break
            current = current.left

        else:
            if current.right is None:
                current.right = new_node
                break
            current = current.right

    return root


# CODE:
# root = TreeNode(4)
# root.left = TreeNode(2)
# root.right = TreeNode(7)
# root.left.left = TreeNode(1)
# root.left.right = TreeNode(3)
#
# root = insert_into_bst(root, 5)
# print(root.right.left.val)  # 5

# TIME COMPLEXITY:
# O(H), where H is the height of the BST.

# SPACE COMPLEXITY:
# O(1), iterative solution.
