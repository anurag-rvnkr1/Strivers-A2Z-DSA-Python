# QUESTION:
# Given a parentheses string, find the minimum number of
# insertions required to make it valid.

# APPROACH:
# Track unmatched opening and closing parentheses.
# If a closing parenthesis has no matching opening one,
# count it as an unmatched closing parenthesis.
# At the end, insert one closing parenthesis for every
# unmatched opening parenthesis.


def min_add_to_make_valid(s: str) -> int:
    open_count = 0
    close_count = 0

    for char in s:
        if char == "(":
            open_count += 1

        elif char == ")":
            if open_count > 0:
                open_count -= 1
            else:
                close_count += 1

        else:
            raise ValueError("Input must contain only '(' and ')'")

    return open_count + close_count


# CODE:
# print(min_add_to_make_valid("())"))   # 1
# print(min_add_to_make_valid("((("))   # 3
# print(min_add_to_make_valid("()"))    # 0
# print(min_add_to_make_valid("()))(("))  # 4
# print(min_add_to_make_valid(""))      # 0

# TIME COMPLEXITY:
# O(N), one traversal of the string.

# SPACE COMPLEXITY:
# O(1), constant auxiliary space.
