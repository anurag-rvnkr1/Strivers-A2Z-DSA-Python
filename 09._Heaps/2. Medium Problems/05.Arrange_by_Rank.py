# QUESTION:
# Replace every array element with its rank.
#
# Equal elements receive equal ranks.
# Rank starts from 1.
#
# Example:
# Input:  [40, 10, 20, 30]
# Output: [4, 1, 2, 3]
#
# Example:
# Input:  [100, 100, 200]
# Output: [1, 1, 2]
#
# APPROACH:
# 1. Create a sorted collection of unique elements.
# 2. Assign ranks in ascending order starting from 1.
# 3. Use a dictionary to map each value to its rank.
# 4. Replace every original element with its rank.

def array_rank_transform(arr: list[int]) -> list[int]:
    sorted_unique = sorted(set(arr))

    rank_map = {
        value: rank
        for rank, value in enumerate(sorted_unique, start=1)
    }

    return [rank_map[num] for num in arr]

# CODE:
# print(array_rank_transform([40, 10, 20, 30]))
# Output: [4, 1, 2, 3]
#
# print(array_rank_transform([100, 100, 200]))
# Output: [1, 1, 2]
#
# print(array_rank_transform([37, 12, 28, 9, 100, 56, 80, 5, 12]))
# Output: [5, 3, 4, 2, 8, 6, 7, 1, 3]
#
# print(array_rank_transform([]))  # []

# TIME COMPLEXITY = O(N log N)
# Sorting the unique elements dominates.
#
# SPACE COMPLEXITY = O(N)
# Unique values and rank dictionary.
