# QUESTION:
# Serialize a binary tree into a string and deserialize
# the string back into the original tree structure.

from collections import deque
from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# Use preorder traversal.
# Represent missing children with a special marker "#".
# During deserialization, consume tokens in preorder
# and reconstruct the tree recursively.


def serialize(root: Optional[TreeNode]) -> str:
    values = []

    def dfs(node: Optional[TreeNode]) -> None:
        if node is None:
            values.append("#")
            return

        values.append(str(node.val))
        dfs(node.left)
        dfs(node.right)

    dfs(root)
    return ",".join(values)


def deserialize(data: str) -> Optional[TreeNode]:
    if not data:
        raise ValueError("Invalid serialized tree")

    values = iter(data.split(","))

    def build() -> Optional[TreeNode]:
        try:
            value = next(values)
        except StopIteration as exc:
            raise ValueError("Incomplete serialized tree") from exc

        if value == "#":
            return None

        try:
            node_value = int(value)
        except ValueError as exc:
            raise ValueError("Invalid node value") from exc

        node = TreeNode(node_value)
        node.left = build()
        node.right = build()

        return node

    root = build()

    # Ensure there are no unused tokens.
    try:
        next(values)
    except StopIteration:
        return root

    raise ValueError("Extra data after serialized tree")


# CODE:
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.right = TreeNode(3)
# root.right.left = TreeNode(4)
# root.right.right = TreeNode(5)
#
# encoded = serialize(root)
# print(encoded)  # 1,2,#,#,3,4,#,#,5,#,#
#
# decoded = deserialize(encoded)
# print(serialize(decoded) == encoded)  # True

# TIME COMPLEXITY:
# Serialization: O(N)
# Deserialization: O(N)

# SPACE COMPLEXITY:
# O(N), serialized tokens and recursion stack.
