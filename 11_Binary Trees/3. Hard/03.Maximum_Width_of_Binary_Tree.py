# QUESTION:
# Find the maximum width of a binary tree.
# Null positions between the end nodes at a level are counted.

from collections import deque
from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# Perform BFS and assign complete-binary-tree indices.
# Normalize indices at each level to keep values manageable.
# Width = last_index - first_index + 1.


def width_of_binary_tree(root: Optional[TreeNode]) -> int:
    if root is None:
        return 0

    queue = deque([(root, 0)])
    maximum_width = 0

    while queue:
        level_size = len(queue)
        first_index = queue[0][1]
        last_index = 0

        for _ in range(level_size):
            node, index = queue.popleft()
            index -= first_index

            last_index = index

            if node.left:
                queue.append((node.left, 2 * index + 1))

            if node.right:
                queue.append((node.right, 2 * index + 2))

        maximum_width = max(maximum_width, last_index + 1)

    return maximum_width


# CODE:
# root = TreeNode(1)
# root.left = TreeNode(3)
# root.right = TreeNode(2)
# root.left.left = TreeNode(5)
# root.left.right = TreeNode(3)
# root.right.right = TreeNode(9)
# print(width_of_binary_tree(root))  # 4

# TIME COMPLEXITY:
# O(N), each node is processed once.

# SPACE COMPLEXITY:
# O(W), where W is the maximum number of nodes at a level.
