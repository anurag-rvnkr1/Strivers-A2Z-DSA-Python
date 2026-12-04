# QUESTION:
# Construct a binary tree using its inorder and postorder traversals.

from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# The last element of postorder is the root.
# Build the right subtree first, then the left subtree,
# because we process postorder backwards.


def build_tree(
    inorder: List[int],
    postorder: List[int]
) -> Optional[TreeNode]:

    if len(inorder) != len(postorder):
        raise ValueError("Traversal lengths do not match")

    if not inorder:
        return None

    position = {value: i for i, value in enumerate(inorder)}
    postorder_index = len(postorder) - 1

    def build(left: int, right: int) -> Optional[TreeNode]:
        nonlocal postorder_index

        if left > right:
            return None

        value = postorder[postorder_index]
        postorder_index -= 1

        root = TreeNode(value)
        mid = position[value]

        root.right = build(mid + 1, right)
        root.left = build(left, mid - 1)

        return root

    return build(0, len(inorder) - 1)


# CODE:
# inorder = [9, 3, 15, 20, 7]
# postorder = [9, 15, 7, 20, 3]
# root = build_tree(inorder, postorder)
# print(root.val)  # 3
# print(root.left.val)  # 9
# print(root.right.val)  # 20

# TIME COMPLEXITY:
# O(N), with average O(1) hashmap lookups.

# SPACE COMPLEXITY:
# O(N) for hashmap and O(H) recursion stack.
