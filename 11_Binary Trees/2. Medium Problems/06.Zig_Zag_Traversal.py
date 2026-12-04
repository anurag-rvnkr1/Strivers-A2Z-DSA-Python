# QUESTION:
# Return the zigzag level-order traversal of a binary tree.
#
# Direction alternates at every level:
# Level 0: Left -> Right
# Level 1: Right -> Left
# Level 2: Left -> Right
#
# Example:
#          1
#        /   \
#       2     3
#      / \   / \
#     4   5 6   7
#
# Output:
# [[1], [3, 2], [4, 5, 6, 7]]
#
# APPROACH:
# 1. Perform level-order traversal using a queue.
# 2. Maintain a flag indicating traversal direction.
# 3. Collect values at every level.
# 4. Reverse alternate levels.
# 5. Toggle the direction after each level.


from collections import deque


def zigzag_level_order(root) -> list[list[int]]:
    if root is None:
        return []

    queue = deque([root])
    result = []

    left_to_right = True

    while queue:
        level_size = len(queue)
        level = []

        for _ in range(level_size):
            node = queue.popleft()

            level.append(node.val)

            if node.left:
                queue.append(node.left)

            if node.right:
                queue.append(node.right)

        if not left_to_right:
            level.reverse()

        result.append(level)

        left_to_right = not left_to_right

    return result


# CODE:
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.right = TreeNode(3)
# root.left.left = TreeNode(4)
# root.left.right = TreeNode(5)
# root.right.left = TreeNode(6)
# root.right.right = TreeNode(7)
#
# print(zigzag_level_order(root))
# Output: [[1], [3, 2], [4, 5, 6, 7]]


# TIME COMPLEXITY = O(N)
# Every node is processed once.
#
# SPACE COMPLEXITY = O(N)
# Queue and output.
