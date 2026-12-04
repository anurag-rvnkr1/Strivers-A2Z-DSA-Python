# QUESTION:
# Given a binary tree and a target node value,
# calculate the minimum time required to burn the entire tree.
# Every second, fire spreads to the left child, right child and parent.

from collections import deque
from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# Build a parent mapping and locate the target node.
# Perform multi-directional BFS starting from the target.
# Each BFS level represents one second of burning.


def minimum_time_to_burn(
    root: Optional[TreeNode],
    target_value: int
) -> int:

    if root is None:
        return 0

    parent = {}
    target = None
    queue = deque([root])

    while queue:
        node = queue.popleft()

        if node.val == target_value:
            target = node

        if node.left:
            parent[node.left] = node
            queue.append(node.left)

        if node.right:
            parent[node.right] = node
            queue.append(node.right)

    if target is None:
        return -1

    visited = {target}
    queue = deque([target])
    time = 0

    while queue:
        spread = False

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
                    spread = True

        if spread:
            time += 1

    return time


# CODE:
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.right = TreeNode(3)
# root.left.left = TreeNode(4)
# root.left.right = TreeNode(5)
# root.left.right.left = TreeNode(7)
# root.left.right.right = TreeNode(8)
# print(minimum_time_to_burn(root, 8))  # 3

# TIME COMPLEXITY:
# O(N), each node is processed a constant number of times.

# SPACE COMPLEXITY:
# O(N), parent mapping, visited set and BFS queue.
