# QUESTION:
# Convert a valid prefix expression into infix notation.
#
# Example:
# Input:  *-A/BC-/AKL
# Output: ((A-(B/C))*((A/K)-L))
#
# APPROACH:
# 1. Traverse the prefix expression from right to left.
# 2. Push operands onto the stack.
# 3. For an operator, pop two operands.
# 4. Combine them as (operand1 operator operand2).
# 5. Push the combined expression back onto the stack.
# 6. The final stack element is the infix expression.


def is_operand(char: str) -> bool:
    return char.isalnum()


def prefix_to_infix(expression: str) -> str:
    stack = []

    for char in reversed(expression):
        if char.isspace():
            continue

        if is_operand(char):
            stack.append(char)

        else:
            if len(stack) < 2:
                raise ValueError("Invalid prefix expression")

            operand1 = stack.pop()
            operand2 = stack.pop()

            combined = (
                "(" + operand1 + char + operand2 + ")"
            )

            stack.append(combined)

    if len(stack) != 1:
        raise ValueError("Invalid prefix expression")

    return stack[0]


# CODE:
# print(prefix_to_infix("*-A/BC-/AKL"))
# Output: ((A-(B/C))*((A/K)-L))
#
# print(prefix_to_infix("+AB"))  # (A+B)
# print(prefix_to_infix("*+AB-CD"))  # ((A+B)*(C-D))


# TIME COMPLEXITY = O(N)
# Each character is processed once.
# String concatenation can add extra cost for long expressions.
#
# SPACE COMPLEXITY = O(N)
# Stack stores intermediate expressions.
