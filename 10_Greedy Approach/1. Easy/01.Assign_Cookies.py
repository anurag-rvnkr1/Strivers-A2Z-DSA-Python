# QUESTION:
# Each child has a greed factor g[i], representing the minimum
# cookie size required to satisfy that child.
#
# Each cookie has a size s[j].
# Each child can receive at most one cookie, and each cookie
# can be assigned to at most one child.
#
# Return the maximum number of satisfied children.
#
# Example:
# g = [1, 2, 3]
# s = [1, 1]
# Output: 1
#
# APPROACH:
# 1. Sort the greed factors and cookie sizes.
# 2. Start with the least greedy child.
# 3. Assign the smallest available cookie that satisfies them.
# 4. Move to the next child after successful assignment.
# 5. Return the number of satisfied children.


def find_content_children(g: list[int], s: list[int]) -> int:
    g.sort()
    s.sort()

    child = 0

    for cookie in s:
        if child == len(g):
            break

        if cookie >= g[child]:
            child += 1

    return child


# CODE:
# print(find_content_children([1, 2, 3], [1, 1]))  # 1
# print(find_content_children([1, 2], [1, 2, 3]))  # 2
# print(find_content_children([5, 6], [1, 2, 3]))  # 0


# TIME COMPLEXITY = O(N log N + M log M)
# N = number of children, M = number of cookies.
#
# SPACE COMPLEXITY = O(1) AUXILIARY
# Sorting is performed in place (implementation-dependent).
