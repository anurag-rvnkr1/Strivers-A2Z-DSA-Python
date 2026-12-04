# QUESTION:
# Return the top view of a binary tree.
#
# The top view contains the first visible node at every
# horizontal distance when viewed from above.
#
# APPROACH:
# 1. Perform level-order traversal.
# 2. Maintain the horizontal distance of each node.
# 3. Record the first node encountered at each distance.
# 4. Return recorded nodes from leftmost to rightmost column.


from collections import deque


def top_view(root) -> list[int]:
    if root is None:
        return []

    first_at_column = {}

    queue = deque([(root, 0)])

    while queue:
        node, column = queue.popleft()

        if column not in first_at_column:
            first_at_column[column] = node.val

        if node.left:
            queue.append((node.left, column - 1))

        if node.right:
            queue.append((node.right, column + 1))

    return [
        first_at_column[column]
        for column in sorted(first_at_column)
    ]


# CODE:
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.right = TreeNode(3)
# root.left.right = TreeNode(4)
# root.left.right.right = TreeNode(5)
# root.left.right.right.right = TreeNode(6)
#
# print(top_view(root))  # [2, 1, 3, 6]


# TIME COMPLEXITY = O(N log N)
# BFS is O(N), sorting horizontal distances is O(N log N).
#
# SPACE COMPLEXITY = O(N)
# Queue and column dictionary.
