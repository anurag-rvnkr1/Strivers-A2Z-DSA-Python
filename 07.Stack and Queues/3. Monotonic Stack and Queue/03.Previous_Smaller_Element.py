# QUESTION:
# For every array element, find the nearest smaller element
# on its left side.
# Return -1 if no smaller element exists.
#
# Example:
# Input:  [1, 6, 2]
# Output: [-1, 1, 1]
#
# APPROACH:
# 1. Traverse from left to right.
# 2. Maintain an increasing monotonic stack.
# 3. Remove elements greater than or equal to current element.
# 4. The stack top is the previous smaller element.
# 5. Push the current element.

def previous_smaller_element(arr: list[int]) -> list[int]:
    stack = []
    result = []

    for num in arr:
        while stack and stack[-1] >= num:
            stack.pop()

        result.append(stack[-1] if stack else -1)
        stack.append(num)

    return result

# CODE:
# print(previous_smaller_element([1, 6, 2]))
# Output: [-1, 1, 1]
#
# print(previous_smaller_element([4, 5, 2, 10, 8]))
# Output: [-1, 4, -1, 2, 2]
#
# print(previous_smaller_element([3, 3, 2]))
# Output: [-1, -1, -1]

# TIME COMPLEXITY = O(N)
# Each element is pushed and popped at most once.
#
# SPACE COMPLEXITY = O(N)
# Stack and result array.
