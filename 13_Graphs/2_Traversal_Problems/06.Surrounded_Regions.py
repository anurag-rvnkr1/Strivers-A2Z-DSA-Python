# QUESTION:
# Given a board containing 'X' and 'O',
# capture all regions of 'O' surrounded by 'X'.
#
# An 'O' connected to a border 'O' must not be captured.


from collections import deque


# APPROACH:
# Start BFS from every border cell containing 'O'.
# Mark all connected 'O' cells as safe.
# After BFS:
# - Remaining 'O' cells are surrounded: change them to 'X'.
# - Safe cells are restored as 'O'.


def solve(board: list[list[str]]) -> None:
    if not board or not board[0]:
        return

    rows, cols = len(board), len(board[0])

    if any(len(row) != cols for row in board):
        raise ValueError("Board must be rectangular")

    queue = deque()

    def add_safe(r: int, c: int) -> None:
        if board[r][c] == "O":
            board[r][c] = "#"
            queue.append((r, c))

    # Add border O cells.
    for c in range(cols):
        add_safe(0, c)
        add_safe(rows - 1, c)

    for r in range(rows):
        add_safe(r, 0)
        add_safe(r, cols - 1)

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
                and board[nr][nc] == "O"
            ):
                board[nr][nc] = "#"
                queue.append((nr, nc))

    # Capture surrounded regions and restore safe regions.
    for r in range(rows):
        for c in range(cols):
            if board[r][c] == "O":
                board[r][c] = "X"
            elif board[r][c] == "#":
                board[r][c] = "O"


# CODE:
# board = [
#     ["X", "X", "X", "X"],
#     ["X", "O", "O", "X"],
#     ["X", "X", "O", "X"],
#     ["X", "O", "X", "X"]
# ]
#
# solve(board)
# print(board)
# [
#     ["X", "X", "X", "X"],
#     ["X", "X", "X", "X"],
#     ["X", "X", "X", "X"],
#     ["X", "O", "X", "X"]
# ]


# TIME COMPLEXITY:
# O(M * N), each cell is processed a constant number of times.

# SPACE COMPLEXITY:
# O(M * N), BFS queue in the worst case.
