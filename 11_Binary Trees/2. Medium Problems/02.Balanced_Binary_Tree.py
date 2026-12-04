# QUESTION:
# Determine whether a binary tree is height-balanced.
#
# A tree is balanced if, for every node:
# abs(height(left) - height(right)) <= 1
#
# Example:
#       1
#      / \
#     2   3
#
# Output: True
#
# APPROACH:
# 1. Recursively calculate subtree heights.
# 2. Return -1 immediately if a subtree is unbalanced.
# 3. Compare left and right heights.
# 4. Return -1 if their difference exceeds 1.
# 5. Otherwise return the current subtree height.
#
# This avoids recalculating subtree heights repeatedly.


def is_balanced(root) -> bool:

    def height(node) -> int:
        if node is None:
            return 0

        left_height = height(node.left)

        if left_height == -1:
            return -1

        right_height = height(node.right)

        if right_height == -1:
            return -1

        if abs(left_height - right_height) > 1:
            return -1

        return max(left_height, right_height) + 1

    return height(root) != -1


# CODE:
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.right = TreeNode(3)
# root.left.left = TreeNode(4)
#
# print(is_balanced(root))  # True
#
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.left.left = TreeNode(3)
# root.left.left.left = TreeNode(4)
#
# print(is_balanced(root))  # False


# TIME COMPLEXITY = O(N)
# Every node is processed once.
#
# SPACE COMPLEXITY = O(H)
# Recursive call stack.
