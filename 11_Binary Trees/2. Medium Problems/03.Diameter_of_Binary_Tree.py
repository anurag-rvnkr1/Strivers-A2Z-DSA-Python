# QUESTION:
# Find the diameter of a binary tree.
#
# Diameter = Number of edges in the longest path
# between any two nodes.
#
# The path does not need to pass through the root.
#
# Example:
#       1
#      / \
#     2   3
#    / \
#   4   5
#
# Output: 3
#
# APPROACH:
# 1. Recursively calculate left subtree height.
# 2. Recursively calculate right subtree height.
# 3. At every node, calculate:
#    left_height + right_height
# 4. Update the maximum diameter.
# 5. Return the current height to the parent.


def diameter_of_binary_tree(root) -> int:
    diameter = 0

    def height(node) -> int:
        nonlocal diameter

        if node is None:
            return 0

        left_height = height(node.left)
        right_height = height(node.right)

        diameter = max(
            diameter,
            left_height + right_height
        )

        return max(left_height, right_height) + 1

    height(root)

    return diameter


# CODE:
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.right = TreeNode(3)
# root.left.left = TreeNode(4)
# root.left.right = TreeNode(5)
#
# print(diameter_of_binary_tree(root))  # 3


# TIME COMPLEXITY = O(N)
# Each node is visited once.
#
# SPACE COMPLEXITY = O(H)
# Recursion stack.
