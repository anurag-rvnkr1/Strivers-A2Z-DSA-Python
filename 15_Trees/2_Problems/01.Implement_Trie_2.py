# QUESTION:
# Implement a Trie supporting:
# 1. insert(word)
# 2. countWordsEqualTo(word)
# 3. countWordsStartingWith(prefix)
# 4. erase(word)
#
# Duplicate words must be counted separately.
# erase() removes only one occurrence.


# APPROACH:
# Each TrieNode stores:
# - children: Character-to-node mapping.
# - cnt_end: Number of words ending at this node.
# - cnt_prefix: Number of words passing through this node.
#
# Insert increments prefix counts along the path.
# Erase decrements counts only when the word exists.


class TrieNode:

    def __init__(self):
        self.children = {}
        self.cnt_end = 0
        self.cnt_prefix = 0


class Trie:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        current = self.root

        for char in word:
            if char not in current.children:
                current.children[char] = TrieNode()

            current = current.children[char]
            current.cnt_prefix += 1

        current.cnt_end += 1

    def countWordsEqualTo(self, word: str) -> int:
        current = self.root

        for char in word:
            if char not in current.children:
                return 0

            current = current.children[char]

        return current.cnt_end

    def countWordsStartingWith(self, prefix: str) -> int:
        current = self.root

        for char in prefix:
            if char not in current.children:
                return 0

            current = current.children[char]

        if prefix == "":
            return self.root.cnt_prefix  # See note below.

        return current.cnt_prefix

    def erase(self, word: str) -> None:
        current = self.root

        # First confirm that the complete word exists.
        for char in word:
            if char not in current.children:
                return

            current = current.children[char]

        if current.cnt_end == 0:
            return

        # Decrement the complete-word count.
        current.cnt_end -= 1

        # Decrement prefix counts along the word path.
        current = self.root

        for char in word:
            current = current.children[char]
            current.cnt_prefix -= 1


# CODE:
# trie = Trie()
#
# trie.insert("apple")
# trie.insert("apple")
# trie.insert("app")
#
# print(trie.countWordsEqualTo("apple"))       # 2
# print(trie.countWordsStartingWith("app"))    # 3
#
# trie.erase("apple")
#
# print(trie.countWordsEqualTo("apple"))       # 1
# print(trie.countWordsStartingWith("app"))    # 2
#
# trie.erase("banana")  # No change; word does not exist.


# TIME COMPLEXITY:
# insert(): O(L)
# countWordsEqualTo(): O(L)
# countWordsStartingWith(): O(L)
# erase(): O(L)

# SPACE COMPLEXITY:
# O(total number of characters inserted).
