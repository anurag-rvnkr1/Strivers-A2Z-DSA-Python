# QUESTION:
# Return the inorder traversal of a binary tree.
#
# Inorder = Left -> Root -> Right
#
# Example:
# Tree:
#       1
#      / \
#     2   3
#
# Output: [2, 1, 3]
#
# APPROACH:
# 1. Recursively traverse the left subtree.
# 2. Visit the root node.
# 3. Recursively traverse the right subtree.


def inorder_traversal(root):
    result = []

    def dfs(node):
        if node is None:
            return

        dfs(node.left)

        result.append(node.val)

        dfs(node.right)

    dfs(root)
    return result


# CODE:
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.right = TreeNode(3)
#
# print(inorder_traversal(root))  # [2, 1, 3]


# TIME COMPLEXITY = O(N)
# Every node is visited once.
#
# SPACE COMPLEXITY = O(H)
# Recursion stack.
