# QUESTION:
# Convert an infix expression into postfix notation.
#
# Example:
# Input:  a+b*(c^d-e)^(f+g*h)-i
# Output: abcd^e-fgh*+^*+i-
#
# APPROACH:
# 1. Use a stack to store operators.
# 2. Append operands directly to the output.
# 3. Push opening parentheses onto the stack.
# 4. On closing parentheses, pop until '('.
# 5. For operators, pop higher-precedence operators.
# 6. Handle '^' as right-associative.
# 7. Pop remaining operators at the end.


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


def infix_to_postfix(expression: str) -> str:
    stack = []
    result = []

    for char in expression:
        if char.isspace():
            continue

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
                        and char != '^'
                    )
                )
            ):
                result.append(stack.pop())

            stack.append(char)

    while stack:
        if stack[-1] == '(':
            raise ValueError("Mismatched parentheses")

        result.append(stack.pop())

    return "".join(result)


# CODE:
# print(infix_to_postfix("a+b"))  # ab+
# print(infix_to_postfix("a+b*c"))  # abc*+
# print(infix_to_postfix("(a+b)*c"))  # ab+c*
# print(infix_to_postfix("a^b^c"))  # abc^^
# print(infix_to_postfix("a+b*(c^d-e)^(f+g*h)-i"))
# Output: abcd^e-fgh*+^*+i-


# TIME COMPLEXITY = O(N)
# Each token is pushed and popped at most once.
#
# SPACE COMPLEXITY = O(N)
# Operator stack and output.
