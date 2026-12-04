# QUESTION:
# Perform preorder traversal without recursion.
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
# 1. Use a stack.
# 2. Push the root.
# 3. Pop a node and record its value.
# 4. Push the right child first.
# 5. Push the left child second.
#
# Since a stack is LIFO, the left child is processed first.


def iterative_preorder(root):
    if root is None:
        return []

    stack = [root]
    result = []

    while stack:
        node = stack.pop()

        result.append(node.val)

        if node.right:
            stack.append(node.right)

        if node.left:
            stack.append(node.left)

    return result


# CODE:
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.right = TreeNode(3)
#
# print(iterative_preorder(root))  # [1, 2, 3]


# TIME COMPLEXITY = O(N)
# Every node is visited once.
#
# SPACE COMPLEXITY = O(H) auxiliary stack.
# O(N) worst case for a skewed tree.
