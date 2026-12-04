# QUESTION:
# Find the maximum depth (height) of a binary tree.
#
# Height = Number of nodes along the longest root-to-leaf path.
#
# Example:
#       1
#      / \
#     2   3
#    /
#   4
#
# Output: 3
#
# APPROACH:
# 1. If the node is None, return 0.
# 2. Recursively calculate left subtree height.
# 3. Recursively calculate right subtree height.
# 4. Return max(left, right) + 1.


def max_depth(root) -> int:
    if root is None:
        return 0

    left_height = max_depth(root.left)
    right_height = max_depth(root.right)

    return max(left_height, right_height) + 1


# CODE:
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.right = TreeNode(3)
# root.left.left = TreeNode(4)
#
# print(max_depth(root))  # 3


# TIME COMPLEXITY = O(N)
# Every node is visited once.
#
# SPACE COMPLEXITY = O(H)
# Recursion stack, where H is the tree height.
