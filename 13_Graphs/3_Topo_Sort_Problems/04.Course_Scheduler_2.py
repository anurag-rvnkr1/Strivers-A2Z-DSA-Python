# QUESTION:
# Given num_courses and prerequisites,
# return a valid order in which all courses can be completed.
#
# prerequisites[i] = [a, b] means b must be completed before a.
#
# If no valid ordering exists, return an empty list.


from collections import deque


# APPROACH:
# Build the directed graph b -> a.
# Apply Kahn's topological sorting algorithm.
# If all courses are processed, return their order.
# Otherwise, a cycle exists, so return [].


def find_order(
    num_courses: int,
    prerequisites: list[list[int]]
) -> list[int]:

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

    order = []

    while queue:
        course = queue.popleft()
        order.append(course)

        for neighbor in adj[course]:
            indegree[neighbor] -= 1

            if indegree[neighbor] == 0:
                queue.append(neighbor)

    return order if len(order) == num_courses else []


# CODE:
# print(find_order(2, [[1, 0]]))  # [0, 1]
# print(find_order(4, [[1, 0], [2, 0], [3, 1], [3, 2]]))
# One valid answer: [0, 1, 2, 3]
# print(find_order(2, [[1, 0], [0, 1]]))  # []


# TIME COMPLEXITY:
# O(N + E).

# SPACE COMPLEXITY:
# O(N + E), adjacency list, indegree array and queue.
