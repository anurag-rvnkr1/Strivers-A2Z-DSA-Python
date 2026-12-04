# QUESTION:
# Construct a binary tree using its inorder and preorder traversals.

from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# Preorder's first element is the root.
# Find its position in inorder to divide left and right subtrees.
# Use a hashmap for O(1) average lookup.


def build_tree(
    preorder: List[int],
    inorder: List[int]
) -> Optional[TreeNode]:

    if len(preorder) != len(inorder):
        raise ValueError("Traversal lengths do not match")

    if not preorder:
        return None

    position = {value: i for i, value in enumerate(inorder)}
    preorder_index = 0

    def build(left: int, right: int) -> Optional[TreeNode]:
        nonlocal preorder_index

        if left > right:
            return None

        value = preorder[preorder_index]
        preorder_index += 1

        root = TreeNode(value)
        mid = position[value]

        root.left = build(left, mid - 1)
        root.right = build(mid + 1, right)

        return root

    return build(0, len(inorder) - 1)


# CODE:
# preorder = [3, 9, 20, 15, 7]
# inorder = [9, 3, 15, 20, 7]
# root = build_tree(preorder, inorder)
# print(root.val)  # 3
# print(root.left.val)  # 9
# print(root.right.val)  # 20

# TIME COMPLEXITY:
# O(N), with average O(1) hashmap lookups.

# SPACE COMPLEXITY:
# O(N) for hashmap and O(H) recursion stack.
