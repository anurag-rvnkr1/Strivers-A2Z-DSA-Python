# QUESTION:
# Find the smallest value in a BST that is greater than
# or equal to the given target.
# Return -1 if no such value exists.

from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# If current value equals target, it is the ceil.
# If current value is greater, save it as a candidate
# and search left for a smaller valid candidate.
# Otherwise search right.


def find_ceil(root: Optional[TreeNode], target: int) -> int:
    answer = -1

    while root:
        if root.val == target:
            return root.val

        if root.val > target:
            answer = root.val
            root = root.left
        else:
            root = root.right

    return answer


# CODE:
# root = TreeNode(5)
# root.left = TreeNode(1)
# root.right = TreeNode(7)
# root.left.right = TreeNode(2)
# root.left.right.right = TreeNode(3)
# print(find_ceil(root, 3))  # 3
# print(find_ceil(root, 4))  # 5
# print(find_ceil(root, 8))  # -1

# TIME COMPLEXITY:
# O(H), where H is the height of the BST.

# SPACE COMPLEXITY:
# O(1), iterative solution.
