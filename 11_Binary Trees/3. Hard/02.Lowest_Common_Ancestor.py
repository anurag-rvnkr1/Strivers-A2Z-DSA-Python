# QUESTION:
# Find the lowest common ancestor (LCA) of two given nodes
# in a binary tree.

from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# Recursively search for both target nodes.
# If the current node matches either target, return it.
# If both left and right subtrees return a node, current node is LCA.


def lowest_common_ancestor(
    root: Optional[TreeNode],
    p: TreeNode,
    q: TreeNode
) -> Optional[TreeNode]:

    if root is None:
        return None

    if root is p or root is q:
        return root

    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)

    if left and right:
        return root

    return left if left else right


# CODE:
# root = TreeNode(3)
# root.left = TreeNode(5)
# root.right = TreeNode(1)
# p, q = root.left, root.right
# print(lowest_common_ancestor(root, p, q).val)  # 3

# TIME COMPLEXITY:
# O(N), where N is the number of nodes.

# SPACE COMPLEXITY:
# O(H) recursion stack, where H is tree height.
