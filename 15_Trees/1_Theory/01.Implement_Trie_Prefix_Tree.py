# QUESTION:
# Implement a Trie (Prefix Tree) supporting three operations:
#
# 1. insert(word): Insert a word into the Trie.
# 2. search(word): Check whether the complete word exists.
# 3. startsWith(prefix): Check whether any word starts with
#    the given prefix.


# APPROACH:
# Each TrieNode stores:
# - children: Dictionary mapping characters to child nodes.
# - is_end: Whether a complete word ends at this node.
#
# Insert:
# Traverse each character and create missing nodes.
# Mark the final node as the end of a word.
#
# Search:
# Traverse all characters and check is_end.
#
# StartsWith:
# Traverse all prefix characters.
# Return True if the entire prefix exists.


class TrieNode:

    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        current = self.root

        for char in word:
            if char not in current.children:
                current.children[char] = TrieNode()

            current = current.children[char]

        current.is_end = True

    def search(self, word: str) -> bool:
        current = self.root

        for char in word:
            if char not in current.children:
                return False

            current = current.children[char]

        return current.is_end

    def startsWith(self, prefix: str) -> bool:
        current = self.root

        for char in prefix:
            if char not in current.children:
                return False

            current = current.children[char]

        return True


# CODE:
# trie = Trie()
#
# trie.insert("apple")
#
# print(trie.search("apple"))     # True
# print(trie.search("app"))       # False
# print(trie.startsWith("app"))   # True
#
# trie.insert("app")
#
# print(trie.search("app"))       # True
# print(trie.startsWith("bat"))   # False


# TIME COMPLEXITY:
# Let L be the length of the input word or prefix.
#
# insert(): O(L)
# search(): O(L)
# startsWith(): O(L)
#
# Dictionary operations take O(1) average time per character.


# SPACE COMPLEXITY:
# O(total number of characters inserted).
#
# In the worst case, N words of average length L
# can create O(N * L) Trie nodes.
