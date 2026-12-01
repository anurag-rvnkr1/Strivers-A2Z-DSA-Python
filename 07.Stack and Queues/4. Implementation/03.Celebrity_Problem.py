# QUESTION:
# Given an N x N matrix M, identify the celebrity at a party.
#
# Celebrity conditions:
# 1. Everyone knows the celebrity.
# 2. The celebrity knows nobody.
#
# M[a][b] = 1 means person a knows person b.
# Return the celebrity's index, or -1 if none exists.
#
# Example:
# Input:
# M = [
#     [0, 1, 0],
#     [0, 0, 0],
#     [0, 1, 0]
# ]
#
# Output: 1
#
# APPROACH:
# 1. Use two pointers to eliminate non-celebrity candidates.
# 2. If a knows b, a cannot be a celebrity.
# 3. Otherwise, b cannot be a celebrity.
# 4. After elimination, only one candidate remains.
# 5. Verify that everyone knows the candidate and
#    the candidate knows nobody.
#
# This is an O(N) space-free optimization of the stack method.


def celebrity(matrix: list[list[int]]) -> int:
    n = len(matrix)

    if n == 0:
        return -1

    if any(len(row) != n for row in matrix):
        raise ValueError("Matrix must be square")

    # Eliminate candidates.
    candidate = 0

    for person in range(1, n):
        if matrix[candidate][person] == 1:
            candidate = person

    # Verify candidate.
    for person in range(n):
        if person == candidate:
            continue

        # Candidate must know nobody.
        # Everyone else must know the candidate.
        if (
            matrix[candidate][person] == 1
            or matrix[person][candidate] == 0
        ):
            return -1

    return candidate


# CODE:
# M = [
#     [0, 1, 0],
#     [0, 0, 0],
#     [0, 1, 0]
# ]
# print(celebrity(M))  # 1
#
# print(celebrity([[0]]))  # 0
# print(celebrity([[0, 1], [1, 0]]))  # -1


# TIME COMPLEXITY = O(N)
# One elimination pass and one verification pass.
#
# SPACE COMPLEXITY = O(1)
# Only a candidate variable is used.
