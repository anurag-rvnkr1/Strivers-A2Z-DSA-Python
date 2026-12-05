# QUESTION:
# Given a sorted dictionary of an alien language,
# containing N words and K distinct starting characters,
# determine the order of the characters.
#
# Return a string representing the alien character order.


from collections import deque


# APPROACH:
# Compare every pair of adjacent dictionary words.
# The first different character determines an ordering:
# character_a -> character_b.
#
# Build a directed graph and perform topological sorting.
#
# Invalid prefix ordering or a cycle means that no valid
# character order exists.


def find_order(
    words: list[str],
    k: int
) -> str:

    if k < 0 or k > 26:
        raise ValueError("k must be between 0 and 26")

    if k == 0:
        return "" if not words else ""

    adj = [set() for _ in range(k)]
    indegree = [0] * k

    # Derive ordering constraints from adjacent words.
    for i in range(len(words) - 1):
        first = words[i]
        second = words[i + 1]

        limit = min(len(first), len(second))

        differing = False

        for j in range(limit):
            if first[j] != second[j]:
                u = ord(first[j]) - ord("a")
                v = ord(second[j]) - ord("a")

                if not (0 <= u < k and 0 <= v < k):
                    raise ValueError("Character outside declared alphabet")

                if v not in adj[u]:
                    adj[u].add(v)
                    indegree[v] += 1

                differing = True
                break

        # A longer word cannot precede its own prefix.
        if not differing and len(first) > len(second):
            return ""

    queue = deque(
        node for node in range(k)
        if indegree[node] == 0
    )

    order = []

    while queue:
        node = queue.popleft()
        order.append(chr(ord("a") + node))

        for neighbor in adj[node]:
            indegree[neighbor] -= 1

            if indegree[neighbor] == 0:
                queue.append(neighbor)

    # If not all K characters were processed, a cycle exists.
    if len(order) != k:
        return ""

    return "".join(order)


# CODE:
# words = ["baa", "abcd", "abca", "cab", "cad"]
# print(find_order(words, 4))
# One valid answer: "bdac"
#
# words = ["caa", "aaa", "aab"]
# print(find_order(words, 3))
# One valid answer: "cab"
#
# words = ["abc", "ab"]
# print(find_order(words, 3))  # "" (invalid prefix ordering)


# TIME COMPLEXITY:
# O(total characters in adjacent word comparisons + K + E)
# where K is the alphabet size and E is the number of
# unique precedence constraints.

# SPACE COMPLEXITY:
# O(K + E), adjacency sets, indegree array and queue.
