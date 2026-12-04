# QUESTION:
# Return the postorder traversal of a binary tree.
#
# Postorder = Left -> Right -> Root
#
# Example:
# Tree:
#       1
#      / \
#     2   3
#
# Output: [2, 3, 1]
#
# APPROACH:
# 1. Recursively traverse the left subtree.
# 2. Recursively traverse the right subtree.
# 3. Visit the root node.


def postorder_traversal(root):
    result = []

    def dfs(node):
        if node is None:
            return

        dfs(node.left)
        dfs(node.right)

        result.append(node.val)

    dfs(root)
    return result


# CODE:
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.right = TreeNode(3)
#
# print(postorder_traversal(root))  # [2, 3, 1]


# TIME COMPLEXITY = O(N)
# Every node is visited once.
#
# SPACE COMPLEXITY = O(H)
# Recursion stack.
