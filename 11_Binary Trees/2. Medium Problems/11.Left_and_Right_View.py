# QUESTION:
# Return the left view and right view of a binary tree.
#
# Left view:
# First visible node at every level.
#
# Right view:
# Last visible node at every level.
#
# APPROACH:
# 1. Perform level-order traversal.
# 2. Process nodes level by level.
# 3. The first node is the left view.
# 4. The last node is the right view.


from collections import deque


def left_side_view(root) -> list[int]:
    if root is None:
        return []

    queue = deque([root])
    result = []

    while queue:
        level_size = len(queue)

        for i in range(level_size):
            node = queue.popleft()

            if i == 0:
                result.append(node.val)

            if node.left:
                queue.append(node.left)

            if node.right:
                queue.append(node.right)

    return result


def right_side_view(root) -> list[int]:
    if root is None:
        return []

    queue = deque([root])
    result = []

    while queue:
        level_size = len(queue)

        for i in range(level_size):
            node = queue.popleft()

            if i == level_size - 1:
                result.append(node.val)

            if node.left:
                queue.append(node.left)

            if node.right:
                queue.append(node.right)

    return result


# CODE:
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.right = TreeNode(3)
# root.left.right = TreeNode(5)
# root.right.right = TreeNode(4)
#
# print(left_side_view(root))   # [1, 2, 5]
# print(right_side_view(root))  # [1, 3, 4]


# TIME COMPLEXITY = O(N)
# Every node is visited once per view.
#
# SPACE COMPLEXITY = O(N)
# Queue and result storage.
