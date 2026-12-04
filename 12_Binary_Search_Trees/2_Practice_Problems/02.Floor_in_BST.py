# QUESTION:
# Find the greatest value in a BST that is smaller than
# or equal to the given target.
# Return -1 if no such value exists.

from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# If current value equals target, return it.
# If current value is smaller, save it as a candidate
# and search right for a larger valid candidate.
# Otherwise search left.


def find_floor(root: Optional[TreeNode], target: int) -> int:
    answer = -1

    while root:
        if root.val == target:
            return root.val

        if root.val < target:
            answer = root.val
            root = root.right
        else:
            root = root.left

    return answer


# CODE:
# root = TreeNode(5)
# root.left = TreeNode(1)
# root.right = TreeNode(7)
# root.left.right = TreeNode(2)
# root.left.right.right = TreeNode(3)
# print(find_floor(root, 3))  # 3
# print(find_floor(root, 4))  # 3
# print(find_floor(root, 0))  # -1

# TIME COMPLEXITY:
# O(H), where H is the height of the BST.

# SPACE COMPLEXITY:
# O(1), iterative solution.
