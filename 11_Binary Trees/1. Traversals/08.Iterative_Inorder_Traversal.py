# QUESTION:
# Perform inorder traversal without recursion.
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
# 1. Start from the root.
# 2. Push all left descendants onto the stack.
# 3. Pop the top node and record its value.
# 4. Move to its right child.
# 5. Repeat until both current node and stack are empty.


def iterative_inorder(root):
    stack = []
    result = []

    current = root

    while current or stack:

        while current:
            stack.append(current)
            current = current.left

        current = stack.pop()

        result.append(current.val)

        current = current.right

    return result


# CODE:
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.right = TreeNode(3)
#
# print(iterative_inorder(root))  # [2, 1, 3]


# TIME COMPLEXITY = O(N)
# Every node is pushed and popped once.
#
# SPACE COMPLEXITY = O(H)
# Stack stores the current root-to-leaf path.
