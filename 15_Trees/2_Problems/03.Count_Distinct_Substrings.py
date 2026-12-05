# QUESTION:
# Given a string s, count the total number of distinct
# substrings, including the empty substring.


# APPROACH:
# Insert every suffix of the string into a Trie.
# Every newly created Trie node represents a new
# distinct substring.
# Add 1 for the empty substring.


class TrieNode:

    def __init__(self):
        self.children = {}


class Trie:

    def __init__(self):
        self.root = TrieNode()
        self.distinct_count = 0

    def insert_suffix(self, suffix: str) -> None:
        current = self.root

        for char in suffix:
            if char not in current.children:
                current.children[char] = TrieNode()
                self.distinct_count += 1

            current = current.children[char]


def count_distinct_substrings(s: str) -> int:
    trie = Trie()

    for i in range(len(s)):
        trie.insert_suffix(s[i:])

    return trie.distinct_count + 1


# CODE:
# print(count_distinct_substrings("abc"))   # 7
# print(count_distinct_substrings("aaaa"))  # 5
# print(count_distinct_substrings(""))      # 1
# print(count_distinct_substrings("abab"))  # 8


# TIME COMPLEXITY:
# O(N^2) expected with dictionary child lookup.
# There are N suffixes and O(N^2) total suffix characters.

# SPACE COMPLEXITY:
# O(N^2) in the worst case for Trie nodes.
