# QUESTION:
# Given arrival and departure times of trains,
# find the minimum number of platforms required so
# that no train needs to wait.
#
# A departing train and an arriving train at the same
# time require separate platforms.
#
# Example:
# arr = [900, 940, 950, 1100, 1500, 1800]
# dep = [910, 1200, 1120, 1130, 1900, 2000]
# Output: 3
#
# APPROACH:
# 1. Sort arrival and departure arrays separately.
# 2. Maintain two pointers:
#    - i for arrivals.
#    - j for departures.
# 3. If arrival <= departure:
#    - A train arrives.
#    - Increase active platforms.
# 4. Otherwise:
#    - A train departs.
#    - Decrease active platforms.
# 5. Track the maximum active platform count.


def find_platform(arr: list[int], dep: list[int]) -> int:
    if len(arr) != len(dep):
        raise ValueError("Arrival and departure arrays must match")

    n = len(arr)

    if n == 0:
        return 0

    arrivals = sorted(arr)
    departures = sorted(dep)

    i = 0
    j = 0

    platforms = 0
    maximum_platforms = 0

    while i < n:
        if arrivals[i] <= departures[j]:
            platforms += 1

            maximum_platforms = max(
                maximum_platforms,
                platforms
            )

            i += 1

        else:
            platforms -= 1
            j += 1

    return maximum_platforms


# CODE:
# print(find_platform(
#     [900, 940, 950, 1100, 1500, 1800],
#     [910, 1200, 1120, 1130, 1900, 2000]
# ))  # 3
#
# print(find_platform([900, 1000], [930, 1030]))  # 1
# print(find_platform([], []))  # 0


# TIME COMPLEXITY = O(N log N)
# Sorting arrivals and departures dominates.
#
# SPACE COMPLEXITY = O(N)
# Sorted copies of both arrays.
