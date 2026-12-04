# QUESTION:
# Find the kth smallest element in a BST.
# K is 1-indexed.
# Return -1 if k is invalid.

from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# Inorder traversal of a BST produces sorted values.
# Stop when the kth node is visited.
# Use an iterative stack to avoid recursion.


def kth_smallest(
    root: Optional[TreeNode],
    k: int
) -> int:

    if k <= 0:
        return -1

    stack = []
    current = root
    count = 0

    while current or stack:
        while current:
            stack.append(current)
            current = current.left

        current = stack.pop()
        count += 1

        if count == k:
            return current.val

        current = current.right

    return -1


# CODE:
# root = TreeNode(3)
# root.left = TreeNode(1)
# root.right = TreeNode(4)
# root.left.right = TreeNode(2)
#
# print(kth_smallest(root, 1))  # 1
# print(kth_smallest(root, 2))  # 2
# print(kth_smallest(root, 3))  # 3
# print(kth_smallest(root, 5))  # -1

# TIME COMPLEXITY:
# O(H + K), where H is the height of the BST.

# SPACE COMPLEXITY:
# O(H), traversal stack.
