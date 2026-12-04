# QUESTION:
# Determine whether a binary tree is symmetric around
# its center.
#
# Example:
# Input:
#       1
#      / \
#     2   2
#    / \ / \
#   3  4 4  3
#
# Output: True
#
# APPROACH:
# 1. Compare the left and right subtrees as mirror images.
# 2. If both nodes are None, return True.
# 3. If only one node is None, return False.
# 4. Check whether their values match.
# 5. Compare:
#    - Left child of first with right child of second.
#    - Right child of first with left child of second.


def is_symmetric(root) -> bool:

    if root is None:
        return True

    def is_mirror(left, right) -> bool:

        if left is None and right is None:
            return True

        if left is None or right is None:
            return False

        return (
            left.val == right.val
            and is_mirror(left.left, right.right)
            and is_mirror(left.right, right.left)
        )

    return is_mirror(root.left, root.right)


# CODE:
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.right = TreeNode(2)
# root.left.left = TreeNode(3)
# root.left.right = TreeNode(4)
# root.right.left = TreeNode(4)
# root.right.right = TreeNode(3)
#
# print(is_symmetric(root))  # True


# TIME COMPLEXITY = O(N)
# Every node is compared at most once.
#
# SPACE COMPLEXITY = O(H)
# Recursive call stack.
