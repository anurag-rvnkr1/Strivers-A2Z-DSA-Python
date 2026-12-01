# QUESTION:
# Find the sum of the minimum element of every contiguous subarray.
# Return the answer modulo 10^9 + 7.
#
# Example:
# Input:  [3, 1, 2, 4]
# Output: 17
#
# Explanation:
# Subarray minimums:
# [3]       -> 3
# [3,1]     -> 1
# [3,1,2]   -> 1
# [3,1,2,4] -> 1
# [1]       -> 1
# [1,2]     -> 1
# [1,2,4]   -> 1
# [2]       -> 2
# [2,4]     -> 2
# [4]       -> 4
# Total = 17
#
# APPROACH:
# 1. Find the index of the previous strictly smaller element.
# 2. Find the index of the next smaller-or-equal element.
# 3. For each arr[i], calculate:
#    left choices  = i - previous_smaller[i]
#    right choices = next_smaller[i] - i
# 4. Contribution = arr[i] * left choices * right choices.
# 5. Sum all contributions modulo 10^9 + 7.
#
# The asymmetric comparisons assign duplicate minimums to
# exactly one index, avoiding double counting.

MOD = 10**9 + 7

def sum_subarray_mins(arr: list[int]) -> int:
    n = len(arr)

    previous_smaller = [-1] * n
    next_smaller = [n] * n

    stack = []

    # Previous strictly smaller element.
    for i in range(n):
        while stack and arr[stack[-1]] > arr[i]:
            stack.pop()

        previous_smaller[i] = stack[-1] if stack else -1
        stack.append(i)

    stack.clear()

    # Next smaller-or-equal element.
    for i in range(n - 1, -1, -1):
        while stack and arr[stack[-1]] >= arr[i]:
            stack.pop()

        next_smaller[i] = stack[-1] if stack else n
        stack.append(i)

    answer = 0

    for i in range(n):
        left = i - previous_smaller[i]
        right = next_smaller[i] - i

        contribution = arr[i] * left * right
        answer = (answer + contribution) % MOD

    return answer

# CODE:
# print(sum_subarray_mins([3, 1, 2, 4]))  # 17
# print(sum_subarray_mins([11, 81, 94, 43, 3]))  # 444
# print(sum_subarray_mins([2, 2]))  # 6

# TIME COMPLEXITY = O(N)
# Two monotonic stack traversals and one contribution pass.
#
# SPACE COMPLEXITY = O(N)
# Two boundary arrays and a stack.
