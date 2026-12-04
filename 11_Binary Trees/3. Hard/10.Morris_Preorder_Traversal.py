# QUESTION:
# Perform preorder traversal without recursion or a stack.

from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# Use temporary threaded links to return to ancestors.
# Visit a node when first encountering it.
# Restore every modified pointer before finishing.


def morris_preorder(root: Optional[TreeNode]) -> List[int]:
    result = []
    current = root

    while current:
        if current.left is None:
            result.append(current.val)
            current = current.right

        else:
            predecessor = current.left

            while (
                predecessor.right
                and predecessor.right is not current
            ):
                predecessor = predecessor.right

            if predecessor.right is None:
                result.append(current.val)
                predecessor.right = current
                current = current.left

            else:
                predecessor.right = None
                current = current.right

    return result


# CODE:
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.right = TreeNode(3)
# root.left.left = TreeNode(4)
# root.left.right = TreeNode(5)
# print(morris_preorder(root))  # [1, 2, 4, 5, 3]

# TIME COMPLEXITY:
# O(N), each edge is traversed a constant number of times.

# SPACE COMPLEXITY:
# O(1) auxiliary space, excluding the returned list.
