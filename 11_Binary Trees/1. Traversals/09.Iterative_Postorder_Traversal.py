# QUESTION:
# Perform postorder traversal without recursion.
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
# Use two stacks.
#
# 1. Push the root into the first stack.
# 2. Pop a node from the first stack.
# 3. Add it to the second stack.
# 4. Push its left and right children into the first stack.
# 5. Continue until the first stack is empty.
# 6. Pop the second stack to obtain postorder.
#
# This reverses Root -> Right -> Left into Left -> Right -> Root.


def iterative_postorder(root):
    if root is None:
        return []

    first_stack = [root]
    second_stack = []

    while first_stack:
        node = first_stack.pop()

        second_stack.append(node)

        if node.left:
            first_stack.append(node.left)

        if node.right:
            first_stack.append(node.right)

    result = []

    while second_stack:
        result.append(second_stack.pop().val)

    return result


# CODE:
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.right = TreeNode(3)
#
# print(iterative_postorder(root))  # [2, 3, 1]


# TIME COMPLEXITY = O(N)
# Every node is processed twice at most.
#
# SPACE COMPLEXITY = O(N)
# Two stacks.
