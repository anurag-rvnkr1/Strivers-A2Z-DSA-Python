# QUESTION:
# Find the path from the root to a target node.
# Also provide a function to collect all root-to-leaf paths.

from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# Use DFS and backtracking. Add a node before exploring its children.
# Remove it when neither subtree contains the target.


def get_path(root: Optional[TreeNode], target: int) -> List[int]:
    path = []

    def dfs(node: Optional[TreeNode]) -> bool:
        if node is None:
            return False

        path.append(node.val)

        if node.val == target:
            return True

        if dfs(node.left) or dfs(node.right):
            return True

        path.pop()
        return False

    dfs(root)
    return path


def all_root_to_leaf_paths(
    root: Optional[TreeNode],
) -> List[List[int]]:
    result = []
    path = []

    def dfs(node: Optional[TreeNode]) -> None:
        if node is None:
            return

        path.append(node.val)

        if node.left is None and node.right is None:
            result.append(path.copy())
        else:
            dfs(node.left)
            dfs(node.right)

        path.pop()

    dfs(root)
    return result


# CODE:
# root = TreeNode(1, TreeNode(2), TreeNode(3))
# print(get_path(root, 2))             # [1, 2]
# print(all_root_to_leaf_paths(root))  # [[1, 2], [1, 3]]

# TIME COMPLEXITY:
# get_path: O(N) worst case
# all_root_to_leaf_paths: O(N + output size)

# SPACE COMPLEXITY:
# O(H) recursion and path space, excluding returned paths.
# H = height of the tree.
