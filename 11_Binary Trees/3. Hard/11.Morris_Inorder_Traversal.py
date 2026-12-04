# QUESTION:
# Perform inorder traversal without recursion or a stack.

from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# Create temporary threaded links from inorder predecessors.
# Visit a node after its left subtree has been processed.
# Restore all temporary links.


def morris_inorder(root: Optional[TreeNode]) -> List[int]:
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
                predecessor.right = current
                current = current.left

            else:
                predecessor.right = None
                result.append(current.val)
                current = current.right

    return result


# CODE:
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.right = TreeNode(3)
# root.left.left = TreeNode(4)
# root.left.right = TreeNode(5)
# print(morris_inorder(root))  # [4, 2, 5, 1, 3]

# TIME COMPLEXITY:
# O(N), each edge is traversed a constant number of times.

# SPACE COMPLEXITY:
# O(1) auxiliary space, excluding the returned list.
