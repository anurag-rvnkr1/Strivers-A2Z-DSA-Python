# QUESTION:
# Implement a BST iterator supporting:
# next() -> returns the next smallest value.
# has_next() -> checks if another value exists.

from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# Use a stack to simulate inorder traversal.
# Initially push the entire left path.
# On next(), pop the smallest node.
# If it has a right subtree, push that subtree's left path.


class BSTIterator:

    def __init__(self, root: Optional[TreeNode]):
        self.stack = []
        self._push_left(root)

    def _push_left(self, node: Optional[TreeNode]) -> None:
        while node:
            self.stack.append(node)
            node = node.left

    def next(self) -> int:
        if not self.stack:
            raise StopIteration("No more elements in BST")

        node = self.stack.pop()

        if node.right:
            self._push_left(node.right)

        return node.val

    def has_next(self) -> bool:
        return bool(self.stack)


# CODE:
# root = TreeNode(7)
# root.left = TreeNode(3)
# root.right = TreeNode(15)
# root.right.left = TreeNode(9)
# root.right.right = TreeNode(20)
#
# iterator = BSTIterator(root)
# print(iterator.next())      # 3
# print(iterator.next())      # 7
# print(iterator.has_next())  # True
# print(iterator.next())      # 9

# TIME COMPLEXITY:
# Constructor: O(H)
# next(): O(H) worst case for a single call,
# but O(1) amortized across a complete traversal.
# has_next(): O(1)

# SPACE COMPLEXITY:
# O(H), stack storage.
