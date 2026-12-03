# QUESTION:
# Given a collection of intervals, find the minimum number
# of intervals to remove so that the remaining intervals
# do not overlap.
#
# Example:
# Input:
# [[1,2], [2,3], [3,4], [1,3]]
#
# Output: 1
#
# APPROACH:
# 1. Sort intervals by ending time.
# 2. Select the interval that finishes earliest.
# 3. Traverse the remaining intervals.
# 4. If current start < previous end:
#    There is an overlap, so remove the current interval.
# 5. Otherwise, keep it and update the previous end.
# 6. Return the number of removed intervals.
#
# Intervals that touch at endpoints are considered non-overlapping.


def erase_overlap_intervals(intervals: list[list[int]]) -> int:
    if not intervals:
        return 0

    for interval in intervals:
        if len(interval) != 2 or interval[0] > interval[1]:
            raise ValueError("Invalid interval")

    intervals_sorted = sorted(
        intervals,
        key=lambda interval: interval[1]
    )

    removed = 0
    previous_end = intervals_sorted[0][1]

    for start, end in intervals_sorted[1:]:

        if start < previous_end:
            removed += 1

        else:
            previous_end = end

    return removed


# CODE:
# print(erase_overlap_intervals(
#     [[1,2], [2,3], [3,4], [1,3]]
# ))  # 1
#
# print(erase_overlap_intervals(
#     [[1,2], [1,2], [1,2]]
# ))  # 2
#
# print(erase_overlap_intervals(
#     [[1,2], [2,3]]
# ))  # 0


# TIME COMPLEXITY = O(N log N)
# Sorting dominates.
#
# SPACE COMPLEXITY = O(N)
# Sorted interval copy.
