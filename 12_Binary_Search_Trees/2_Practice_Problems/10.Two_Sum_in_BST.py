# QUESTION:
# Given a BST and a target value k,
# determine whether two distinct nodes sum to k.

from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# Use two inorder iterators:
# 1. Ascending iterator: smallest to largest.
# 2. Descending iterator: largest to smallest.
#
# Apply the two-pointer technique until the pointers meet.


class BSTIterator:

    def __init__(self, root: Optional[TreeNode], reverse: bool = False):
        self.stack = []
        self.reverse = reverse
        self._push(root)

    def _push(self, node: Optional[TreeNode]) -> None:
        while node:
            self.stack.append(node)
            node = node.right if self.reverse else node.left

    def next(self) -> Optional[int]:
        if not self.stack:
            return None

        node = self.stack.pop()

        if self.reverse:
            self._push(node.left)
        else:
            self._push(node.right)

        return node.val


def find_target(root: Optional[TreeNode], k: int) -> bool:
    if root is None:
        return False

    ascending = BSTIterator(root)
    descending = BSTIterator(root, reverse=True)

    left = ascending.next()
    right = descending.next()

    while left is not None and right is not None and left < right:
        total = left + right

        if total == k:
            return True

        if total < k:
            left = ascending.next()
        else:
            right = descending.next()

    return False


# CODE:
# root = TreeNode(5)
# root.left = TreeNode(3)
# root.right = TreeNode(6)
# root.left.left = TreeNode(2)
# root.left.right = TreeNode(4)
# root.right.right = TreeNode(7)
#
# print(find_target(root, 9))   # True: 2 + 7
# print(find_target(root, 28))  # False

# TIME COMPLEXITY:
# O(N), at most O(N) iterator advances.

# SPACE COMPLEXITY:
# O(H), each iterator stores at most O(H) nodes.
