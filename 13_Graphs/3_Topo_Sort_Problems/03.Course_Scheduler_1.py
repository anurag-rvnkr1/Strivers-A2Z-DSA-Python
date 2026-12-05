# QUESTION:
# There are num_courses courses numbered from 0 to n-1.
#
# prerequisites[i] = [a, b] means course b must be completed
# before course a.
#
# Return True if all courses can be completed.
# Otherwise return False.


from collections import deque


# APPROACH:
# Build a directed graph:
# b -> a
#
# Use Kahn's algorithm.
# If all courses are processed, there is no cycle
# and all courses can be completed.


def can_finish(
    num_courses: int,
    prerequisites: list[list[int]]
) -> bool:

    adj = [[] for _ in range(num_courses)]
    indegree = [0] * num_courses

    for course, prerequisite in prerequisites:
        if not (
            0 <= course < num_courses
            and 0 <= prerequisite < num_courses
        ):
            raise ValueError("Invalid course number")

        adj[prerequisite].append(course)
        indegree[course] += 1

    queue = deque(
        course for course in range(num_courses)
        if indegree[course] == 0
    )

    completed = 0

    while queue:
        course = queue.popleft()
        completed += 1

        for neighbor in adj[course]:
            indegree[neighbor] -= 1

            if indegree[neighbor] == 0:
                queue.append(neighbor)

    return completed == num_courses


# CODE:
# print(can_finish(2, [[1, 0]]))  # True
# print(can_finish(2, [[1, 0], [0, 1]]))  # False
# print(can_finish(4, [[1, 0], [2, 1], [3, 2]]))  # True
# print(can_finish(0, []))  # True


# TIME COMPLEXITY:
# O(N + E), N = number of courses,
# E = number of prerequisites.

# SPACE COMPLEXITY:
# O(N + E), adjacency list, indegree array and queue.
