# QUESTION:
# Given a list of CPU tasks and a cooldown period n,
# find the minimum number of time units required to execute
# all tasks.
#
# The same task must have at least n intervals between
# consecutive executions. Idle intervals are allowed.
#
# Example:
# Input: tasks = ["A","A","A","B","B","B"], n = 2
# Output: 8
#
# One possible schedule:
# A B idle A B idle A B
#
# APPROACH:
# 1. Count the frequency of each task.
# 2. Find the maximum task frequency, max_freq.
# 3. Count how many tasks have this maximum frequency.
# 4. Calculate the minimum schedule length:
#
#    (max_freq - 1) * (n + 1) + max_count
#
# 5. The final answer is the maximum of this value and
#    the total number of tasks.

from collections import Counter

def least_interval(tasks: list[str], n: int) -> int:
    if n < 0:
        raise ValueError("Cooldown cannot be negative")

    if not tasks:
        return 0

    frequency = Counter(tasks)

    max_freq = max(frequency.values())

    max_count = sum(
        1 for count in frequency.values()
        if count == max_freq
    )

    intervals = (
        (max_freq - 1) * (n + 1) + max_count
    )

    return max(len(tasks), intervals)

# CODE:
# print(least_interval(
#     ["A", "A", "A", "B", "B", "B"], 2
# ))
# Output: 8
#
# print(least_interval(
#     ["A", "A", "A", "B", "B", "B"], 0
# ))
# Output: 6
#
# print(least_interval(
#     ["A", "A", "A", "B", "B", "B"], 3
# ))
# Output: 10
#
# print(least_interval(["A", "A", "A"], 2))  # 7

# TIME COMPLEXITY = O(N)
# Task frequency counting and maximum-frequency calculation.
#
# SPACE COMPLEXITY = O(U)
# U = number of distinct tasks.
# For uppercase English letters, U <= 26.
