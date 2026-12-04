# QUESTION:
# Return the vertical traversal of a binary tree.
#
# Rules:
# 1. Nodes in smaller column positions come first.
# 2. Within a column, nodes at smaller row positions come first.
# 3. If nodes share the same row and column,
#    sort them by their values.
#
# Coordinate rules:
# Root       = (row=0, column=0)
# Left child = (row+1, column-1)
# Right child= (row+1, column+1)
#
# APPROACH:
# 1. Perform BFS using a queue.
# 2. Store (row, value) for every column.
# 3. Sort each column by row and then value.
# 4. Return columns from left to right.


from collections import defaultdict, deque


def vertical_traversal(root) -> list[list[int]]:
    if root is None:
        return []

    columns = defaultdict(list)

    queue = deque([(root, 0, 0)])

    while queue:
        node, row, column = queue.popleft()

        columns[column].append((row, node.val))

        if node.left:
            queue.append(
                (node.left, row + 1, column - 1)
            )

        if node.right:
            queue.append(
                (node.right, row + 1, column + 1)
            )

    result = []

    for column in sorted(columns):
        entries = sorted(columns[column])

        result.append([
            value for row, value in entries
        ])

    return result


# CODE:
# root = TreeNode(3)
# root.left = TreeNode(9)
# root.right = TreeNode(20)
# root.right.left = TreeNode(15)
# root.right.right = TreeNode(7)
#
# print(vertical_traversal(root))
# Output: [[9], [3, 15], [20], [7]]


# TIME COMPLEXITY = O(N log N)
# Sorting columns and their node entries.
#
# SPACE COMPLEXITY = O(N)
# Queue and column storage.
