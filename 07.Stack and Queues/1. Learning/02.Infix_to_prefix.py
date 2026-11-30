# QUESTION:
# Convert an infix expression into prefix notation.
#
# Example:
# Input:  ((A-(B/C))*((A/K)-L))
# Output: *-A/BC-/AKL
#
# APPROACH:
# 1. Reverse the infix expression.
# 2. Swap opening and closing parentheses.
# 3. Convert the modified expression to postfix.
# 4. Reverse the postfix result to obtain prefix.
#
# For this conversion, '^' associativity must be handled
# correctly when processing the reversed expression.


def precedence(op: str) -> int:
    priorities = {
        '+': 1,
        '-': 1,
        '*': 2,
        '/': 2,
        '^': 3
    }

    return priorities.get(op, 0)


def is_operand(char: str) -> bool:
    return char.isalnum()


def infix_to_prefix(expression: str) -> str:
    # Remove whitespace and reverse expression.
    expression = "".join(expression.split())[::-1]

    # Swap parentheses.
    reversed_expression = []

    for char in expression:
        if char == '(':
            reversed_expression.append(')')
        elif char == ')':
            reversed_expression.append('(')
        else:
            reversed_expression.append(char)

    expression = "".join(reversed_expression)

    stack = []
    result = []

    for char in expression:
        if is_operand(char):
            result.append(char)

        elif char == '(':
            stack.append(char)

        elif char == ')':
            while stack and stack[-1] != '(':
                result.append(stack.pop())

            if not stack:
                raise ValueError("Mismatched parentheses")

            stack.pop()

        else:
            while (
                stack
                and stack[-1] != '('
                and (
                    precedence(stack[-1]) > precedence(char)
                    or (
                        precedence(stack[-1]) == precedence(char)
                        and char == '^'
                    )
                )
            ):
                result.append(stack.pop())

            stack.append(char)

    while stack:
        if stack[-1] == '(':
            raise ValueError("Mismatched parentheses")

        result.append(stack.pop())

    return "".join(result[::-1])


# CODE:
# print(infix_to_prefix("a+b"))  # +ab
# print(infix_to_prefix("a+b*c"))  # +a*bc
# print(infix_to_prefix("((A-(B/C))*((A/K)-L))"))
# Output: *-A/BC-/AKL
# print(infix_to_prefix("a^b^c"))  # ^a^bc


# TIME COMPLEXITY = O(N)
# Reversal, stack processing and final reversal are linear.
#
# SPACE COMPLEXITY = O(N)
# Reversed expression, stack and output.
