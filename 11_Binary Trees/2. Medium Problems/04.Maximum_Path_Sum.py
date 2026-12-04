# QUESTION:
# Find the maximum path sum of a non-empty path in a
# binary tree.
#
# A path may start and end at any two nodes.
# It does not need to pass through the root.
#
# Example:
#       -10
#       / \
#      9  20
#         / \
#        15  7
#
# Output: 42
#
# Explanation:
# 15 + 20 + 7 = 42
#
# APPROACH:
# 1. Recursively find maximum gain from left subtree.
# 2. Recursively find maximum gain from right subtree.
# 3. Ignore negative gains using max(0, gain).
# 4. Calculate path through current node:
#    node.val + left_gain + right_gain.
# 5. Update global maximum.
# 6. Return only one-sided gain to the parent.


def max_path_sum(root) -> int:
    if root is None:
        raise ValueError("Tree must contain at least one node")

    maximum_sum = float("-inf")

    def max_gain(node) -> int:
        nonlocal maximum_sum

        if node is None:
            return 0

        left_gain = max(0, max_gain(node.left))
        right_gain = max(0, max_gain(node.right))

        current_path = (
            node.val + left_gain + right_gain
        )

        maximum_sum = max(maximum_sum, current_path)

        return node.val + max(left_gain, right_gain)

    max_gain(root)

    return maximum_sum


# CODE:
# root = TreeNode(-10)
# root.left = TreeNode(9)
# root.right = TreeNode(20)
# root.right.left = TreeNode(15)
# root.right.right = TreeNode(7)
#
# print(max_path_sum(root))  # 42
#
# root = TreeNode(-3)
# print(max_path_sum(root))  # -3


# TIME COMPLEXITY = O(N)
# Every node is visited once.
#
# SPACE COMPLEXITY = O(H)
# Recursion stack.
