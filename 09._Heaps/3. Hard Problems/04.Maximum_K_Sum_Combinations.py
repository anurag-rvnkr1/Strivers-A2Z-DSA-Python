# QUESTION:
# Given two arrays A and B of equal length N, find the
# K largest sums formed by adding one element from A
# and one element from B.
#
# Return the sums in descending order.
#
# Example:
# A = [3, 2]
# B = [1, 4]
# K = 2
#
# Output: [7, 6]
#
# APPROACH:
# 1. Sort both arrays in ascending order.
# 2. Start with the largest pair: A[N-1] + B[N-1].
# 3. Use a max heap to store candidate sums and their indices.
# 4. Each time the largest sum is extracted:
#    - Add it to the answer.
#    - Generate the next candidate by decreasing either index.
# 5. Use a visited set to prevent processing the same pair twice.
# 6. Stop after extracting K combinations.

import heapq

def maximum_k_sum_combinations(
    A: list[int],
    B: list[int],
    K: int
) -> list[int]:

    if len(A) != len(B):
        raise ValueError("Arrays must have equal lengths")

    n = len(A)

    if K <= 0 or n == 0:
        return []

    K = min(K, n * n)

    A = sorted(A)
    B = sorted(B)

    # Python heapq is a min heap, so negate the sums.
    max_heap = [
        (-(A[n - 1] + B[n - 1]), n - 1, n - 1)
    ]

    visited = {(n - 1, n - 1)}

    result = []

    while max_heap and len(result) < K:
        negative_sum, i, j = heapq.heappop(max_heap)

        result.append(-negative_sum)

        # Candidate with previous A element.
        if i - 1 >= 0 and (i - 1, j) not in visited:
            visited.add((i - 1, j))

            new_sum = A[i - 1] + B[j]

            heapq.heappush(
                max_heap,
                (-new_sum, i - 1, j)
            )

        # Candidate with previous B element.
        if j - 1 >= 0 and (i, j - 1) not in visited:
            visited.add((i, j - 1))

            new_sum = A[i] + B[j - 1]

            heapq.heappush(
                max_heap,
                (-new_sum, i, j - 1)
            )

    return result

# CODE:
# print(maximum_k_sum_combinations(
#     [3, 2], [1, 4], 2
# ))
# Output: [7, 6]
#
# print(maximum_k_sum_combinations(
#     [1, 4, 2, 3], [2, 5, 1, 6], 4
# ))
# Output: [10, 9, 9, 8]

# TIME COMPLEXITY = O(N log N + K log K)
# Sorting takes O(N log N).
# At most O(K) candidate pairs are inserted and extracted.
#
# SPACE COMPLEXITY = O(K + N)
# Sorted arrays, heap and visited set.
