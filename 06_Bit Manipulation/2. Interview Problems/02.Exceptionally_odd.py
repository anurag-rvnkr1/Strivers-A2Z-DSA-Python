# QUESTION:
# Given an array in which every number occurs an even
# number of times except one number that occurs an odd
# number of times, find that exceptional number.
#
# Example:
# Input: [1, 2, 3, 2, 3, 1, 3]
# Output: 3
#
# APPROACH:
# 1. Initialize XOR result to 0.
# 2. XOR every array element with the result.
# 3. Equal numbers cancel each other because:
#       x ^ x = 0
# 4. XOR with zero preserves the number:
#       x ^ 0 = x
# 5. Only the exceptional number remains.


def get_odd_occurrence(arr: list[int]) -> int:
    xor_result = 0

    for num in arr:
        xor_result ^= num

    return xor_result


# CODE:
# print(get_odd_occurrence([1, 2, 3, 2, 3, 1, 3]))  # 3
# print(get_odd_occurrence([5, 5, 7]))              # 7
# print(get_odd_occurrence([10, 20, 20]))           # 10
# print(get_odd_occurrence([4]))                    # 4


# TIME COMPLEXITY = O(N)
# Every element is visited once.
#
# SPACE COMPLEXITY = O(1)
# Only one XOR variable is maintained.
