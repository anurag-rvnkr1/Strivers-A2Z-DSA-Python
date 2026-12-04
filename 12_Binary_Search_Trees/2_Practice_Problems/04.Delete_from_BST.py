# QUESTION:
# Delete a node with the given key from a BST
# and return the updated root.

from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# APPROACH:
# Search for the node.
# Case 1: Leaf node -> remove it.
# Case 2: One child -> replace node with its child.
# Case 3: Two children -> replace its value with the
# inorder predecessor (maximum value in left subtree),
# then delete that predecessor.


def delete_node(
    root: Optional[TreeNode],
    key: int
) -> Optional[TreeNode]:

    if root is None:
        return None

    if key < root.val:
        root.left = delete_node(root.left, key)

    elif key > root.val:
        root.right = delete_node(root.right, key)

    else:
        if root.left is None:
            return root.right

        if root.right is None:
            return root.left

        predecessor = root.left

        while predecessor.right:
            predecessor = predecessor.right

        root.val = predecessor.val
        root.left = delete_node(root.left, predecessor.val)

    return root


# CODE:
# root = TreeNode(5)
# root.left = TreeNode(3)
# root.right = TreeNode(6)
# root.left.left = TreeNode(2)
# root.left.right = TreeNode(4)
# root.right.right = TreeNode(7)
#
# root = delete_node(root, 3)
# print(root.left.val)        # 4
# print(root.left.left.val)   # 2
# print(root.left.right)      # None

# TIME COMPLEXITY:
# O(H), where H is the height of the BST.

# SPACE COMPLEXITY:
# O(H), recursion stack.
