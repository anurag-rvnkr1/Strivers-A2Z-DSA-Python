# QUESTION:
# Given begin_word, end_word and a word list,
# return the length of the shortest transformation sequence.
#
# Each transformation changes exactly one character.
# Every intermediate word must be present in word_list.
# Return 0 if no valid transformation exists.


from collections import defaultdict, deque
import string


# APPROACH:
# Use BFS because every transformation has equal cost.
#
# Instead of comparing every pair of words:
# For each character position, replace it with a-z.
# If the generated word exists in the dictionary,
# it is a valid next word.


def ladder_length(
    begin_word: str,
    end_word: str,
    word_list: list[str]
) -> int:

    if begin_word == end_word:
        return 1

    word_set = set(word_list)

    if end_word not in word_set:
        return 0

    if any(len(word) != len(begin_word) for word in word_set):
        word_set = {
            word for word in word_set
            if len(word) == len(begin_word)
        }

    word_set.discard(begin_word)

    queue = deque([(begin_word, 1)])

    while queue:
        word, steps = queue.popleft()
        chars = list(word)

        for i in range(len(chars)):
            original = chars[i]

            for char in string.ascii_lowercase:
                if char == original:
                    continue

                chars[i] = char
                next_word = "".join(chars)

                if next_word == end_word:
                    return steps + 1

                if next_word in word_set:
                    word_set.remove(next_word)
                    queue.append((next_word, steps + 1))

            chars[i] = original

    return 0


# CODE:
# begin_word = "hit"
# end_word = "cog"
# word_list = ["hot", "dot", "dog", "lot", "log", "cog"]
# print(ladder_length(begin_word, end_word, word_list))  # 5
#
# begin_word = "hit"
# end_word = "cog"
# word_list = ["hot", "dot", "dog", "lot", "log"]
# print(ladder_length(begin_word, end_word, word_list))  # 0


# TIME COMPLEXITY:
# O(N * L * 26) expected, where:
# N = number of words and L = word length.
# Each word is processed at most once.

# SPACE COMPLEXITY:
# O(N * L), word set and BFS queue.
