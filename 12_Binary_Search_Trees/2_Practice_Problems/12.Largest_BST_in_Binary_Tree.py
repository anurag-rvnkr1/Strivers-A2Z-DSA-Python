# QUESTION:
# Given a binary tree, find the size of the largest
# subtree that is also a valid BST.

from typing import Optional, NamedTuple
import math


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class SubtreeInfo(NamedTuple):
    is_bst: bool
    size: int
    minimum: float
    maximum: float


# APPROACH:
# Use postorder traversal.
# For each node, obtain information from both subtrees:
# - Whether each subtree is a BST.
# - Its size, minimum and maximum.
#
# Current subtree is a BST when:
# left.max < node.val < right.min
# and both child subtrees are BSTs.
#
# Otherwise, return the larger valid BST size found below.


def largest_bst_subtree(root: Optional[TreeNode]) -> int:

    def solve(node: Optional[TreeNode]) -> SubtreeInfo:
        if node is None:
            return SubtreeInfo(
                True,
                0,
                math.inf,
                -math.inf
            )

        left = solve(node.left)
        right = solve(node.right)

        if (
            left.is_bst
            and right.is_bst
            and left.maximum < node.val < right.minimum
        ):
            size = left.size + right.size + 1

            return SubtreeInfo(
                True,
                size,
                min(left.minimum, node.val),
                max(right.maximum, node.val)
            )

        return SubtreeInfo(
            False,
            max(left.size, right.size),
            -math.inf,
            math.inf
        )

    return solve(root).size


# CODE:
# root = TreeNode(20)
# root.left = TreeNode(15)
# root.right = TreeNode(40)
# root.left.left = TreeNode(14)
# root.left.right = TreeNode(18)
# root.right.left = TreeNode(30)
# root.right.right = TreeNode(60)
#
# print(largest_bst_subtree(root))  # 7
#
# root2 = TreeNode(10)
# root2.left = TreeNode(5)
# root2.right = TreeNode(15)
# root2.right.left = TreeNode(6)
# root2.right.right = TreeNode(20)
# print(largest_bst_subtree(root2))  # 2

# TIME COMPLEXITY:
# O(N), each node is processed once.

# SPACE COMPLEXITY:
# O(H), recursion stack.
