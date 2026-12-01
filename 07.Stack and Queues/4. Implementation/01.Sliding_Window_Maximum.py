# QUESTION:
# Given an array and a window size k, find the maximum
# element in every contiguous sliding window.
#
# Example:
# Input:  nums = [1,3,-1,-3,5,3,6,7], k = 3
# Output: [3,3,5,5,6,7]
#
# APPROACH:
# 1. Use a deque to store indices, not values.
# 2. Maintain indices in decreasing order of their values.
# 3. Remove indices that are outside the current window.
# 4. Remove smaller or equal elements from the back.
# 5. The front index always represents the window maximum.
# 6. Append its value to the result once a full window forms.


from collections import deque


def max_sliding_window(nums: list[int], k: int) -> list[int]:
    n = len(nums)

    if k <= 0 or k > n:
        raise ValueError("Window size must be between 1 and len(nums)")

    dq = deque()
    result = []

    for i in range(n):
        # Remove indices outside the current window.
        while dq and dq[0] <= i - k:
            dq.popleft()

        # Maintain decreasing order of values.
        while dq and nums[dq[-1]] <= nums[i]:
            dq.pop()

        dq.append(i)

        # Record maximum once the first full window is formed.
        if i >= k - 1:
            result.append(nums[dq[0]])

    return result


# CODE:
# print(max_sliding_window(
#     [1, 3, -1, -3, 5, 3, 6, 7], 3
# ))
# Output: [3, 3, 5, 5, 6, 7]
#
# print(max_sliding_window([1], 1))  # [1]
# print(max_sliding_window([4, 4, 4], 2))  # [4, 4]


# TIME COMPLEXITY = O(N)
# Each index enters and leaves the deque at most once.
#
# SPACE COMPLEXITY = O(K)
# The deque contains at most k indices.
