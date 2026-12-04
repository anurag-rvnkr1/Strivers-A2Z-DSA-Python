# QUESTION:
# Return the preorder traversal of a binary tree.
#
# Preorder = Root -> Left -> Right
#
# Example:
# Tree:
#       1
#      / \
#     2   3
#
# Output: [1, 2, 3]
#
# APPROACH:
# 1. Visit the root node.
# 2. Recursively traverse the left subtree.
# 3. Recursively traverse the right subtree.


def preorder_traversal(root):
    result = []

    def dfs(node):
        if node is None:
            return

        result.append(node.val)

        dfs(node.left)
        dfs(node.right)

    dfs(root)
    return result


# CODE:
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.right = TreeNode(3)
#
# print(preorder_traversal(root))  # [1, 2, 3]


# TIME COMPLEXITY = O(N)
# Every node is visited once.
#
# SPACE COMPLEXITY = O(H)
# Recursion stack; O(N) worst case for a skewed tree.
