# QUESTION:
# Flatten a binary tree into a linked list in preorder.
# The linked list must use right pointers.
# All left pointers must become None.

from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# Use an in-place preorder transformation.
# Connect the rightmost node of the left subtree
# to the original right subtree.
# Move the left subtree to the right.


def flatten(root: Optional[TreeNode]) -> None:
    current = root

    while current:
        if current.left:
            predecessor = current.left

            while predecessor.right:
                predecessor = predecessor.right

            predecessor.right = current.right
            current.right = current.left
            current.left = None

        current = current.right


# CODE:
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.right = TreeNode(5)
# root.left.left = TreeNode(3)
# root.left.right = TreeNode(4)
# root.right.right = TreeNode(6)
#
# flatten(root)
#
# current = root
# while current:
#     print(current.val, end=" ")  # 1 2 3 4 5 6
#     assert current.left is None
#     current = current.right

# TIME COMPLEXITY:
# O(N), amortized across predecessor traversals.

# SPACE COMPLEXITY:
# O(1) auxiliary space.
