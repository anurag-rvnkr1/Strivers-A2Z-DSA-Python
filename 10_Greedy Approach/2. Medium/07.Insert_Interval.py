# QUESTION:
# Given a sorted list of non-overlapping intervals,
# insert a new interval and merge overlaps if necessary.
#
# Example:
# intervals = [[1,2], [3,5], [6,7], [8,10], [12,16]]
# newInterval = [4,8]
#
# Output:
# [[1,2], [3,10], [12,16]]
#
# APPROACH:
# Three cases:
#
# 1. Current interval is completely before new interval.
#    Append current interval.
#
# 2. Current interval is completely after new interval.
#    Append the merged new interval, then remaining intervals.
#
# 3. Intervals overlap.
#    Merge by updating the new interval boundaries.
#
# Assumption:
# Input intervals are sorted and initially non-overlapping.


def insert(
    intervals: list[list[int]],
    new_interval: list[int]
) -> list[list[int]]:

    if len(new_interval) != 2 or new_interval[0] > new_interval[1]:
        raise ValueError("Invalid new interval")

    result = []

    new_start, new_end = new_interval

    for start, end in intervals:

        if start > end:
            raise ValueError("Invalid interval")

        # Current interval comes before new interval.
        if end < new_start:
            result.append([start, end])

        # Current interval comes after new interval.
        elif start > new_end:
            result.append([new_start, new_end])

            # The remaining original intervals are already sorted.
            result.extend(
                [a, b] for a, b in intervals[
                    intervals.index([start, end]) + 1:
                ]
            )

            return result

        # Overlapping intervals.
        else:
            new_start = min(new_start, start)
            new_end = max(new_end, end)

    result.append([new_start, new_end])

    return result


# CODE:
# print(insert(
#     [[1,2], [3,5], [6,7], [8,10], [12,16]],
#     [4,8]
# ))
# Output: [[1,2], [3,10], [12,16]]
#
# print(insert([[1,3], [6,9]], [2,5]))
# Output: [[1,5], [6,9]]
#
# print(insert([], [5,7]))  # [[5,7]]


# TIME COMPLEXITY = O(N)
# One traversal of the intervals.
#
# SPACE COMPLEXITY = O(N)
# Result array.
