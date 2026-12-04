# QUESTION:
# Find the lowest common ancestor of two given nodes in a BST.
# A node can be an ancestor of itself.

from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# If both target values are smaller, move left.
# If both target values are greater, move right.
# Otherwise, current node is the split point and hence LCA.


def lowest_common_ancestor(
    root: Optional[TreeNode],
    p: TreeNode,
    q: TreeNode
) -> Optional[TreeNode]:

    if root is None:
        return None

    while root:
        if p.val < root.val and q.val < root.val:
            root = root.left

        elif p.val > root.val and q.val > root.val:
            root = root.right

        else:
            return root

    return None


# CODE:
# root = TreeNode(6)
# root.left = TreeNode(2)
# root.right = TreeNode(8)
# root.left.left = TreeNode(0)
# root.left.right = TreeNode(4)
# root.right.left = TreeNode(7)
# root.right.right = TreeNode(9)
#
# p, q = root.left, root.right
# result = lowest_common_ancestor(root, p, q)
# print(result.val)  # 6

# TIME COMPLEXITY:
# O(H), where H is the height of the BST.

# SPACE COMPLEXITY:
# O(1), iterative solution.
