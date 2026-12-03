# QUESTION:
# Given start and end times of N meetings, find the maximum
# number of meetings that can be conducted in one room.
#
# A meeting can start only after the previous meeting ends.
# start_time == previous_end_time is NOT allowed.
#
# Example:
# start = [1, 3, 0, 5, 8, 5]
# end   = [2, 4, 6, 7, 9, 9]
# Output: 4
#
# APPROACH:
# 1. Pair every meeting's start and end time.
# 2. Sort meetings by their ending time.
# 3. Select the meeting that finishes earliest.
# 4. Select the next meeting only if its start time is
#    strictly greater than the last selected end time.
# 5. Count selected meetings.


def max_meetings(start: list[int], end: list[int]) -> int:
    if len(start) != len(end):
        raise ValueError("Start and end arrays must have equal length")

    n = len(start)

    if n == 0:
        return 0

    meetings = sorted(
        (end[i], start[i], i + 1)
        for i in range(n)
    )

    count = 0
    previous_end = float("-inf")

    for finish, beginning, meeting_id in meetings:
        if beginning > previous_end:
            count += 1
            previous_end = finish

    return count


# CODE:
# print(max_meetings(
#     [1, 3, 0, 5, 8, 5],
#     [2, 4, 6, 7, 9, 9]
# ))  # 4
#
# print(max_meetings([1, 2], [2, 3]))  # 1
# print(max_meetings([], []))  # 0


# TIME COMPLEXITY = O(N log N)
# Sorting meetings dominates.
#
# SPACE COMPLEXITY = O(N)
# Stores the meeting tuples.
