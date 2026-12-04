# QUESTION:
# Given the root of a Binary Search Tree and a target value,
# find the node containing that value.
# Return the subtree rooted at that node.
# Return None if the value does not exist.

from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# Use the BST property:
# 1. If target == current value, return current node.
# 2. If target < current value, search left.
# 3. If target > current value, search right.


def search_bst(
    root: Optional[TreeNode],
    target: int
) -> Optional[TreeNode]:

    if root is None:
        return None

    if root.val == target:
        return root

    if target < root.val:
        return search_bst(root.left, target)

    return search_bst(root.right, target)


# CODE:
# root = TreeNode(4)
# root.left = TreeNode(2)
# root.right = TreeNode(7)
# root.left.left = TreeNode(1)
# root.left.right = TreeNode(3)
#
# result = search_bst(root, 2)
# print(result.val if result else None)  # 2
#
# result = search_bst(root, 5)
# print(result)  # None

# TIME COMPLEXITY:
# Average / balanced BST: O(log N)
# Worst case / skewed BST: O(N)

# SPACE COMPLEXITY:
# O(H) recursion stack.
# Balanced BST: O(log N)
# Worst case: O(N)
