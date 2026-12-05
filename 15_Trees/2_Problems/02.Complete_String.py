# QUESTION:
# Given a list of strings, find the longest complete string.
#
# A string is complete when every non-empty prefix
# of that string exists in the input list.
#
# If multiple strings have the same maximum length,
# return the lexicographically smallest one.
#
# Return "None" if no complete string exists.


# APPROACH:
# Insert all strings into a Trie.
# For each candidate string, check every prefix.
# Every prefix must end at a complete-word node.
# Choose the longest valid candidate.
# Resolve equal lengths lexicographically.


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

    def is_complete(self, word: str) -> bool:
        current = self.root

        for char in word:
            if char not in current.children:
                return False

            current = current.children[char]

            if not current.is_end:
                return False

        return True


def complete_string(words: list[str]) -> str:
    trie = Trie()

    for word in words:
        trie.insert(word)

    answer = ""

    for word in words:
        if trie.is_complete(word):
            if (
                len(word) > len(answer)
                or (
                    len(word) == len(answer)
                    and word < answer
                )
            ):
                answer = word

    return answer if answer else "None"


# CODE:
# words = ["ab", "abc", "a", "bp"]
# print(complete_string(words))  # "abc"
#
# words = ["n", "ni", "nin", "ninj", "ninja", "ninga"]
# print(complete_string(words))  # "ninja"
#
# words = ["ab", "bc"]
# print(complete_string(words))  # "None"


# TIME COMPLEXITY:
# Let N = number of words and L = maximum word length.
# Trie construction: O(total input characters).
# Validation: O(total input characters).
# Overall: O(total input characters).

# SPACE COMPLEXITY:
# O(total input characters) for the Trie.
