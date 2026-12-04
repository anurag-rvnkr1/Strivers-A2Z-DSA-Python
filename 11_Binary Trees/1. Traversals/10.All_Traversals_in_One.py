# QUESTION:
# Given the root of a binary tree, return all three traversals:
# 1. Inorder
# 2. Preorder
# 3. Postorder
#
# Example:
# Tree:
#       1
#      / \
#     2   3
#
# Output:
# Inorder:   [2, 1, 3]
# Preorder:  [1, 2, 3]
# Postorder: [2, 3, 1]
#
# APPROACH:
# Use a stack of (node, state) pairs.
#
# State 1:
#   Process the node for preorder.
#   Then visit its left subtree.
#
# State 2:
#   Process the node for inorder.
#   Then visit its right subtree.
#
# State 3:
#   Process the node for postorder.
#
# This obtains all three traversals in one DFS traversal.


def all_traversals(root):
    if root is None:
        return [], [], []

    preorder = []
    inorder = []
    postorder = []

    stack = [(root, 1)]

    while stack:
        node, state = stack.pop()

        if state == 1:
            # Preorder position.
            preorder.append(node.val)

            stack.append((node, 2))

            if node.left:
                stack.append((node.left, 1))

        elif state == 2:
            # Inorder position.
            inorder.append(node.val)

            stack.append((node, 3))

            if node.right:
                stack.append((node.right, 1))

        else:
            # Postorder position.
            postorder.append(node.val)

    return preorder, inorder, postorder


# CODE:
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.right = TreeNode(3)
# root.left.left = TreeNode(4)
# root.left.right = TreeNode(5)
#
# pre, ino, post = all_traversals(root)
#
# print("Preorder:", pre)
# print("Inorder:", ino)
# print("Postorder:", post)
#
# Output:
# Preorder: [1, 2, 4, 5, 3]
# Inorder: [4, 2, 5, 1, 3]
# Postorder: [4, 5, 2, 3, 1]


# TIME COMPLEXITY = O(N)
# Every node is processed in three states.
#
# SPACE COMPLEXITY = O(N)
# Explicit stack and three result arrays.
