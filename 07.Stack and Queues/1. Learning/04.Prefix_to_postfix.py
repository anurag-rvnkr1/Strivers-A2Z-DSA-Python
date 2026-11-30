# QUESTION:
# Convert a valid prefix expression into postfix notation.
#
# Example:
# Input:  *-A/BC-/AKL
# Output: ABC/-AK/L-*
#
# APPROACH:
# 1. Traverse the prefix expression from right to left.
# 2. Push operands onto the stack.
# 3. When an operator is found, pop two operands.
# 4. Combine them as operand1 + operand2 + operator.
# 5. Push the combined expression back onto the stack.
# 6. Return the final stack element.


def is_operand(char: str) -> bool:
    return char.isalnum()


def prefix_to_postfix(expression: str) -> str:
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

            stack.append(operand1 + operand2 + char)

    if len(stack) != 1:
        raise ValueError("Invalid prefix expression")

    return stack[0]


# CODE:
# print(prefix_to_postfix("*-A/BC-/AKL"))
# Output: ABC/-AK/L-*
#
# print(prefix_to_postfix("+AB"))  # AB+


# TIME COMPLEXITY = O(N)
# Each character is processed once.
# String concatenation can add extra cost for long expressions.
#
# SPACE COMPLEXITY = O(N)
# Stack stores intermediate expressions.
