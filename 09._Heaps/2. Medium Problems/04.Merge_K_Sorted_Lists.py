# QUESTION:
# Given K sorted linked lists, merge them into one sorted
# linked list.
#
# Example:
# List 1: 1 -> 4 -> 5
# List 2: 1 -> 3 -> 4
# List 3: 2 -> 6
#
# Output:
# 1 -> 1 -> 2 -> 3 -> 4 -> 4 -> 5 -> 6
#
# APPROACH:
# 1. Insert the head of every non-empty list into a min heap.
# 2. Store (node value, unique counter, node).
# 3. Extract the smallest node.
# 4. Attach it to the merged list.
# 5. Insert its next node into the heap.
# 6. Continue until all lists are merged.
#
# The unique counter prevents Python from comparing Node objects
# when two nodes have equal values.


import heapq
from itertools import count
from typing import Optional


class ListNode:
    def __init__(
        self,
        val: int = 0,
        next: Optional["ListNode"] = None
    ):
        self.val = val
        self.next = next


def merge_k_lists(
    lists: list[Optional[ListNode]]
) -> Optional[ListNode]:

    min_heap = []
    counter = count()

    for node in lists:
        if node:
            heapq.heappush(
                min_heap,
                (node.val, next(counter), node)
            )

    dummy = ListNode()
    tail = dummy

    while min_heap:
        _, _, node = heapq.heappop(min_heap)

        next_node = node.next

        # Reuse the original node instead of creating a copy.
        tail.next = node
        tail = node

        if next_node:
            heapq.heappush(
                min_heap,
                (next_node.val, next(counter), next_node)
            )

    tail.next = None

    return dummy.next


# Helper functions for testing.

def build_linked_list(values: list[int]) -> Optional[ListNode]:
    dummy = ListNode()
    tail = dummy

    for value in values:
        tail.next = ListNode(value)
        tail = tail.next

    return dummy.next


def linked_list_to_list(head: Optional[ListNode]) -> list[int]:
    result = []

    while head:
        result.append(head.val)
        head = head.next

    return result


# CODE:
# lists = [
#     build_linked_list([1, 4, 5]),
#     build_linked_list([1, 3, 4]),
#     build_linked_list([2, 6])
# ]
#
# merged = merge_k_lists(lists)
# print(linked_list_to_list(merged))
# Output: [1, 1, 2, 3, 4, 4, 5, 6]


# TIME COMPLEXITY = O(N log K)
# N = total nodes across all linked lists.
# K = number of linked lists.
#
# SPACE COMPLEXITY = O(K) AUXILIARY
# Heap contains at most one node per list.
# The output reuses existing nodes.
