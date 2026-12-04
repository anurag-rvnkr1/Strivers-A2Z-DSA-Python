# QUESTION:
# Construct a BST from its preorder traversal.

from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# Preorder visits root, left subtree, right subtree.
# Maintain an upper bound for each recursive subtree.
# If the next value exceeds the bound, it belongs elsewhere.
# Consume each value exactly once.


def bst_from_preorder(preorder: List[int]) -> Optional[TreeNode]:
    index = 0

    def build(upper_bound: float) -> Optional[TreeNode]:
        nonlocal index

        if index == len(preorder):
            return None

        value = preorder[index]

        if value >= upper_bound:
            return None

        index += 1
        node = TreeNode(value)

        node.left = build(value)
        node.right = build(upper_bound)

        return node

    root = build(float("inf"))

    if index != len(preorder):
        raise ValueError("Input is not a valid BST preorder traversal")

    return root


# CODE:
# preorder = [8, 5, 1, 7, 10, 12]
# root = bst_from_preorder(preorder)
#
# print(root.val)        # 8
# print(root.left.val)   # 5
# print(root.right.val)  # 10

# TIME COMPLEXITY:
# O(N), each preorder element is processed once.

# SPACE COMPLEXITY:
# O(H), recursion stack.
# Worst case: O(N) for a skewed BST.
