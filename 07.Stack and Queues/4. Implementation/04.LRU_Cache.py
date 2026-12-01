# QUESTION:
# Design a Least Recently Used (LRU) Cache.
#
# Operations:
# get(key):
#   Return the value if key exists, otherwise -1.
#   Mark the accessed key as recently used.
#
# put(key, value):
#   Insert or update a key-value pair.
#   If capacity is exceeded, remove the least recently used key.
#
# APPROACH:
# Use a combination of:
# 1. HashMap (dictionary): O(1) key lookup.
# 2. Doubly Linked List: O(1) insertion and removal.
#
# Ordering:
# Most Recently Used <-> Least Recently Used
#
# The front is the most recently used.
# The back is the least recently used.


class Node:
    def __init__(self, key=0, value=0):
        self.key = key
        self.value = value

        self.prev = None
        self.next = None


class LRUCache:

    def __init__(self, capacity: int):
        if capacity < 0:
            raise ValueError("Capacity cannot be negative")

        self.capacity = capacity
        self.cache = {}

        # Dummy head and tail simplify list operations.
        self.head = Node()
        self.tail = Node()

        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node: Node) -> None:
        previous = node.prev
        following = node.next

        previous.next = following
        following.prev = previous

    def _add_to_front(self, node: Node) -> None:
        node.prev = self.head
        node.next = self.head.next

        self.head.next.prev = node
        self.head.next = node

    def _move_to_front(self, node: Node) -> None:
        self._remove(node)
        self._add_to_front(node)

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        node = self.cache[key]

        # Mark as recently used.
        self._move_to_front(node)

        return node.value

    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return

        # Update existing key.
        if key in self.cache:
            node = self.cache[key]
            node.value = value

            self._move_to_front(node)
            return

        # Evict least recently used key.
        if len(self.cache) >= self.capacity:
            lru_node = self.tail.prev

            self._remove(lru_node)
            del self.cache[lru_node.key]

        # Insert new key at the front.
        new_node = Node(key, value)

        self._add_to_front(new_node)
        self.cache[key] = new_node


# CODE:
# lru = LRUCache(2)
#
# lru.put(1, 1)
# lru.put(2, 2)
# print(lru.get(1))  # 1
#
# lru.put(3, 3)
# print(lru.get(2))  # -1
#
# lru.put(4, 4)
# print(lru.get(1))  # -1
# print(lru.get(3))  # 3
# print(lru.get(4))  # 4


# TIME COMPLEXITY:
# get() = O(1)
# put() = O(1)
#
# SPACE COMPLEXITY = O(CAPACITY)
# HashMap and doubly linked list store cache entries.
