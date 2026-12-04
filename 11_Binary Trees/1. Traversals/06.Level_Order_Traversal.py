# QUESTION:
# Return the level-order traversal of a binary tree.
# Nodes at each level must be returned from left to right.
#
# Example:
# Tree:
#          1
#        /   \
#       2     3
#      / \     \
#     4   5     6
#
# Output:
# [
#   [1],
#   [2, 3],
#   [4, 5, 6]
# ]
#
# APPROACH:
# 1. Use a queue.
# 2. Insert the root node.
# 3. Process exactly the number of nodes currently in the queue.
# 4. Collect their values for the current level.
# 5. Add their children to the queue.
# 6. Repeat until the queue is empty.


from collections import deque


def level_order(root):
    if root is None:
        return []

    queue = deque([root])
    result = []

    while queue:
        level = []

        level_size = len(queue)

        for _ in range(level_size):
            node = queue.popleft()

            level.append(node.val)

            if node.left:
                queue.append(node.left)

            if node.right:
                queue.append(node.right)

        result.append(level)

    return result


# CODE:
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.right = TreeNode(3)
# root.left.left = TreeNode(4)
# root.left.right = TreeNode(5)
#
# print(level_order(root))
# Output: [[1], [2, 3], [4, 5]]


# TIME COMPLEXITY = O(N)
# Every node is inserted and removed from the queue once.
#
# SPACE COMPLEXITY = O(N)
# Queue and result storage.
