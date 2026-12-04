# QUESTION:
# Given an array representing the inorder traversal of a BST,
# check whether it is valid.
#
# A BST's inorder traversal must be in strictly increasing order
# when duplicate values are not allowed.

from typing import List


# APPROACH:
# Traverse the array once.
# If any previous element is greater than or equal to
# the current element, the sequence is invalid.


def is_valid_bst(order: List[int]) -> bool:
    for i in range(1, len(order)):
        if order[i - 1] >= order[i]:
            return False

    return True


# CODE:
# print(is_valid_bst([1, 2, 3, 4, 5]))  # True
# print(is_valid_bst([1, 3, 2, 4]))     # False
# print(is_valid_bst([1, 2, 2, 3]))     # False
# print(is_valid_bst([]))              # True

# TIME COMPLEXITY:
# O(N), where N is the number of elements.

# SPACE COMPLEXITY:
# O(1), constant auxiliary space.
