# QUESTION:
# Given a binary tree, a target node and an integer K,
# return all node values at distance K from the target.

from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# First build a parent mapping using BFS.
# Then perform BFS from the target node in three directions:
# left child, right child and parent.
# A visited set prevents revisiting nodes.


def distance_k(
    root: Optional[TreeNode],
    target: TreeNode,
    k: int
) -> List[int]:

    if root is None or k < 0:
        return []

    parent = {}
    queue = deque([root])

    while queue:
        node = queue.popleft()

        if node.left:
            parent[node.left] = node
            queue.append(node.left)

        if node.right:
            parent[node.right] = node
            queue.append(node.right)

    visited = {target}
    queue = deque([target])
    distance = 0

    while queue and distance < k:
        for _ in range(len(queue)):
            node = queue.popleft()

            for neighbor in (
                node.left,
                node.right,
                parent.get(node)
            ):
                if neighbor and neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        distance += 1

    return [node.val for node in queue]


# CODE:
# root = TreeNode(3)
# root.left = TreeNode(5)
# root.right = TreeNode(1)
# root.left.left = TreeNode(6)
# root.left.right = TreeNode(2)
# root.left.right.left = TreeNode(7)
# root.left.right.right = TreeNode(4)
# root.right.left = TreeNode(0)
# root.right.right = TreeNode(8)
# print(distance_k(root, root.left, 2))  # [7, 4, 1]

# TIME COMPLEXITY:
# O(N), building the parent map and BFS.

# SPACE COMPLEXITY:
# O(N), parent map, visited set and queue.
