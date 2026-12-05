# QUESTION:
# Given an image represented by a matrix, starting position
# (sr, sc), and a new color, perform flood fill.
#
# Change all four-directionally connected pixels that have
# the same original color as the starting pixel.


from collections import deque


# APPROACH:
# Remember the original starting color.
# If it already equals the new color, return immediately.
# Otherwise run BFS and recolor matching neighboring pixels.


def flood_fill(
    image: list[list[int]],
    sr: int,
    sc: int,
    color: int
) -> list[list[int]]:

    if not image or not image[0]:
        return image

    rows, cols = len(image), len(image[0])

    if any(len(row) != cols for row in image):
        raise ValueError("Image must be rectangular")

    if not (0 <= sr < rows and 0 <= sc < cols):
        raise ValueError("Starting position is out of range")

    original_color = image[sr][sc]

    if original_color == color:
        return image

    queue = deque([(sr, sc)])
    image[sr][sc] = color

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    while queue:
        r, c = queue.popleft()

        for dr, dc in directions:
            nr, nc = r + dr, c + dc

            if (
                0 <= nr < rows
                and 0 <= nc < cols
                and image[nr][nc] == original_color
            ):
                image[nr][nc] = color
                queue.append((nr, nc))

    return image


# CODE:
# image = [
#     [1, 1, 1],
#     [1, 1, 0],
#     [1, 0, 1]
# ]
# print(flood_fill(image, 1, 1, 2))
# [
#     [2, 2, 2],
#     [2, 2, 0],
#     [2, 0, 1]
# ]


# TIME COMPLEXITY:
# O(M * N), each pixel is visited at most once.

# SPACE COMPLEXITY:
# O(M * N), BFS queue in the worst case.
