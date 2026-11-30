# QUESTION:
# Convert a valid postfix expression into infix notation.
#
# Example:
# Input:  ab*c+
# Output: ((a*b)+c)
#
# APPROACH:
# 1. Traverse the postfix expression from left to right.
# 2. Push operands onto the stack.
# 3. When an operator is found, pop two operands.
# 4. Combine them as (operand1 operator operand2).
# 5. Push the combined expression back onto the stack.
# 6. Return the final stack element.


def is_operand(char: str) -> bool:
    return char.isalnum()


def postfix_to_infix(expression: str) -> str:
    stack = []

    for char in expression:
        if char.isspace():
            continue

        if is_operand(char):
            stack.append(char)

        else:
            if len(stack) < 2:
                raise ValueError("Invalid postfix expression")

            operand2 = stack.pop()
            operand1 = stack.pop()

            combined = (
                "(" + operand1 + char + operand2 + ")"
            )

            stack.append(combined)

    if len(stack) != 1:
        raise ValueError("Invalid postfix expression")

    return stack[0]


# CODE:
# print(postfix_to_infix("ab*c+"))
# Output: ((a*b)+c)
#
# print(postfix_to_infix("AB+CD-*"))
# Output: ((A+B)*(C-D))


# TIME COMPLEXITY = O(N)
# Each character is processed once.
# String concatenation can add extra cost for long expressions.
#
# SPACE COMPLEXITY = O(N)
# Stack stores intermediate expressions.
