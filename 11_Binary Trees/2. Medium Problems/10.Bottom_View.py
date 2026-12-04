# QUESTION:
# Return the bottom view of a binary tree.
#
# The bottom view contains the last visible node at every
# horizontal distance when viewed from below.
#
# APPROACH:
# 1. Perform level-order traversal.
# 2. Track each node's horizontal distance and depth.
# 3. Overwrite the value recorded for that column.
# 4. BFS ensures deeper nodes replace shallower nodes.
# 5. Return columns from left to right.
#
# For equal depth and column, BFS's left-to-right order
# means the later encountered node is selected.


from collections import deque


def bottom_view(root) -> list[int]:
    if root is None:
        return []

    bottom_at_column = {}

    queue = deque([(root, 0, 0)])

    while queue:
        node, column, depth = queue.popleft()

        # Later BFS nodes overwrite earlier nodes.
        bottom_at_column[column] = (depth, node.val)

        if node.left:
            queue.append(
                (node.left, column - 1, depth + 1)
            )

        if node.right:
            queue.append(
                (node.right, column + 1, depth + 1)
            )

    return [
        bottom_at_column[column][1]
        for column in sorted(bottom_at_column)
    ]


# CODE:
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.right = TreeNode(3)
# root.left.right = TreeNode(4)
# root.left.right.right = TreeNode(5)
# root.left.right.right.right = TreeNode(6)
#
# print(bottom_view(root))  # [2, 4, 5, 6]


# TIME COMPLEXITY = O(N log N)
# BFS plus sorting horizontal distances.
#
# SPACE COMPLEXITY = O(N)
# Queue and column dictionary.
