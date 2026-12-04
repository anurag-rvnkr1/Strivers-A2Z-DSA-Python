# QUESTION:
# Given the roots of two binary trees, determine whether
# they are identical.
#
# Two trees are identical when:
# 1. They have the same structure.
# 2. Corresponding nodes have equal values.
#
# APPROACH:
# 1. If both nodes are None, return True.
# 2. If only one node is None, return False.
# 3. Compare node values.
# 4. Recursively compare left subtrees.
# 5. Recursively compare right subtrees.


def is_same_tree(p, q) -> bool:
    if p is None and q is None:
        return True

    if p is None or q is None:
        return False

    return (
        p.val == q.val
        and is_same_tree(p.left, q.left)
        and is_same_tree(p.right, q.right)
    )


# CODE:
# p = TreeNode(1)
# p.left = TreeNode(2)
# p.right = TreeNode(3)
#
# q = TreeNode(1)
# q.left = TreeNode(2)
# q.right = TreeNode(3)
#
# print(is_same_tree(p, q))  # True


# TIME COMPLEXITY = O(N)
# Each corresponding node pair is checked once.
#
# SPACE COMPLEXITY = O(H)
# Recursive call stack.
