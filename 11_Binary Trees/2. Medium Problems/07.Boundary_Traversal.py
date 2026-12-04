# QUESTION:
# Return the boundary traversal of a binary tree
# in anti-clockwise order.
#
# Boundary consists of:
# 1. Root.
# 2. Left boundary excluding leaves.
# 3. All leaf nodes from left to right.
# 4. Right boundary excluding leaves, in reverse order.
#
# APPROACH:
# Separate the problem into three traversals:
# 1. Collect left boundary.
# 2. Collect all leaf nodes.
# 3. Collect right boundary in reverse.
#
# Avoid adding leaf nodes twice.


def boundary_traversal(root) -> list[int]:
    if root is None:
        return []

    def is_leaf(node) -> bool:
        return node.left is None and node.right is None

    result = []

    # Step 1: Add root.
    if not is_leaf(root):
        result.append(root.val)

    # Step 2: Add left boundary, excluding leaves.
    current = root.left

    while current:
        if not is_leaf(current):
            result.append(current.val)

        if current.left:
            current = current.left
        else:
            current = current.right

    # Step 3: Add all leaves from left to right.
    def add_leaves(node):
        if node is None:
            return

        if is_leaf(node):
            result.append(node.val)
            return

        add_leaves(node.left)
        add_leaves(node.right)

    add_leaves(root)

    # Step 4: Collect right boundary, excluding leaves.
    right_boundary = []
    current = root.right

    while current:
        if not is_leaf(current):
            right_boundary.append(current.val)

        if current.right:
            current = current.right
        else:
            current = current.left

    # Reverse right boundary.
    result.extend(reversed(right_boundary))

    return result


# CODE:
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.right = TreeNode(3)
# root.left.left = TreeNode(4)
# root.left.right = TreeNode(5)
# root.right.right = TreeNode(6)
#
# print(boundary_traversal(root))
# Output: [1, 2, 4, 5, 6, 3]


# TIME COMPLEXITY = O(N)
# Each node is visited a constant number of times.
#
# SPACE COMPLEXITY = O(H)
# Traversal stack and boundary storage.
