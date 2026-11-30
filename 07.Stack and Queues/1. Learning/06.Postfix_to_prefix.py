# QUESTION:
# Convert a valid postfix expression into prefix notation.
#
# Example:
# Input:  ABC/-AK/L-*
# Output: *-A/BC-/AKL
#
# APPROACH:
# 1. Traverse the postfix expression from left to right.
# 2. Push operands onto the stack.
# 3. When an operator is encountered, pop two operands.
# 4. Combine them as operator + operand1 + operand2.
# 5. Push the combined expression back onto the stack.
# 6. Return the final stack element.


def is_operand(char: str) -> bool:
    return char.isalnum()


def postfix_to_prefix(expression: str) -> str:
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

            stack.append(char + operand1 + operand2)

    if len(stack) != 1:
        raise ValueError("Invalid postfix expression")

    return stack[0]


# CODE:
# print(postfix_to_prefix("ABC/-AK/L-*"))
# Output: *-A/BC-/AKL
#
# print(postfix_to_prefix("AB+CD-*"))
# Output: *+AB-CD


# TIME COMPLEXITY = O(N)
# Each character is processed once.
# String concatenation can add extra cost for long expressions.
#
# SPACE COMPLEXITY = O(N)
# Stack stores intermediate expressions.
