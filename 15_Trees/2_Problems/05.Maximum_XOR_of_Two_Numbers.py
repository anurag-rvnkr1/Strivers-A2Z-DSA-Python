# QUESTION:
# Given an integer array nums, find the maximum XOR
# of any two elements.
#
# Return 0 when fewer than two elements are provided.


# APPROACH:
# Build a Binary Trie storing the bits of every number.
#
# For each number:
# - Traverse from the most significant bit to the least.
# - Prefer the opposite bit in the Trie.
# - Choosing the opposite bit produces 1 in the XOR result.
# - If it is unavailable, follow the same bit.
#
# Return the maximum XOR value found.


class TrieNode:

    def __init__(self):
        self.children = [None, None]


class BinaryTrie:

    def __init__(self, highest_bit: int):
        self.root = TrieNode()
        self.highest_bit = highest_bit

    def insert(self, num: int) -> None:
        current = self.root

        for bit_position in range(self.highest_bit, -1, -1):
            bit = (num >> bit_position) & 1

            if current.children[bit] is None:
                current.children[bit] = TrieNode()

            current = current.children[bit]

    def find_max_xor(self, num: int) -> int:
        current = self.root
        maximum_xor = 0

        for bit_position in range(self.highest_bit, -1, -1):
            bit = (num >> bit_position) & 1
            opposite = 1 - bit

            if current.children[opposite] is not None:
                maximum_xor |= 1 << bit_position
                current = current.children[opposite]
            else:
                current = current.children[bit]

        return maximum_xor


def find_maximum_xor(nums: list[int]) -> int:
    if len(nums) < 2:
        return 0

    if any(num < 0 for num in nums):
        raise ValueError("All numbers must be non-negative")

    highest_bit = max(nums).bit_length() - 1

    trie = BinaryTrie(highest_bit)

    for num in nums:
        trie.insert(num)

    answer = 0

    for num in nums:
        answer = max(answer, trie.find_max_xor(num))

    return answer


# CODE:
# nums = [3, 10, 5, 25, 2, 8]
# print(find_maximum_xor(nums))  # 28
#
# nums = [0, 1]
# print(find_maximum_xor(nums))  # 1
#
# nums = [2, 4]
# print(find_maximum_xor(nums))  # 6
#
# nums = [7]
# print(find_maximum_xor(nums))  # 0
#
# nums = [0, 0, 0]
# print(find_maximum_xor(nums))  # 0


# TIME COMPLEXITY:
# Let B be the number of bits in the largest input number.
# Trie construction: O(N * B)
# Querying: O(N * B)
# Overall: O(N * B)

# SPACE COMPLEXITY:
# O(N * B) for the Binary Trie.
