# QUESTION:
# Generate the nth term of the Count and Say sequence.
#
# countAndSay(1) = "1"
# Each next term describes consecutive digit groups
# in the previous term.


# APPROACH:
# Start with "1".
# For every next term:
# 1. Count consecutive equal characters.
# 2. Append the count followed by the character.
# Repeat until the nth term is generated.


def count_and_say(n: int) -> str:
    if n <= 0:
        raise ValueError("n must be a positive integer")

    result = "1"

    for _ in range(n - 1):
        next_result = []
        i = 0

        while i < len(result):
            j = i

            while j < len(result) and result[j] == result[i]:
                j += 1

            next_result.append(str(j - i))
            next_result.append(result[i])

            i = j

        result = "".join(next_result)

    return result


# CODE:
# print(count_and_say(1))  # "1"
# print(count_and_say(2))  # "11"
# print(count_and_say(3))  # "21"
# print(count_and_say(4))  # "1211"
# print(count_and_say(5))  # "111221"
# print(count_and_say(6))  # "312211"

# TIME COMPLEXITY:
# Depends on the total length of all generated terms.
# If L_i is the length of term i:
# O(L_1 + L_2 + ... + L_n)

# SPACE COMPLEXITY:
# O(L_n) for the current and next generated terms.
