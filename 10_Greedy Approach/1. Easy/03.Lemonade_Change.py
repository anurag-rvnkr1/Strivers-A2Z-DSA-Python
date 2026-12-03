# QUESTION:
# Each lemonade costs $5.
# Customers pay using $5, $10, or $20 bills.
# Initially, you have no change.
#
# Determine whether you can provide correct change
# to every customer in queue order.
#
# Example:
# Input:  [5, 5, 5, 10, 20]
# Output: True
#
# APPROACH:
# Maintain counts of $5 and $10 bills.
#
# For a $5 bill:
#   Accept it without giving change.
#
# For a $10 bill:
#   Give one $5 bill as change.
#
# For a $20 bill:
#   Prefer one $10 and one $5.
#   Otherwise, give three $5 bills.
#
# Return False whenever the required change is unavailable.


def lemonade_change(bills: list[int]) -> bool:
    five_count = 0
    ten_count = 0

    for bill in bills:

        if bill == 5:
            five_count += 1

        elif bill == 10:
            if five_count < 1:
                return False

            five_count -= 1
            ten_count += 1

        elif bill == 20:
            if ten_count >= 1 and five_count >= 1:
                ten_count -= 1
                five_count -= 1

            elif five_count >= 3:
                five_count -= 3

            else:
                return False

        else:
            raise ValueError("Bills must be 5, 10, or 20")

    return True


# CODE:
# print(lemonade_change([5, 5, 5, 10, 20]))  # True
# print(lemonade_change([5, 5, 10, 10, 20]))  # False
# print(lemonade_change([5, 5, 10]))  # True
# print(lemonade_change([10]))  # False


# TIME COMPLEXITY = O(N)
# Every customer is processed once.
#
# SPACE COMPLEXITY = O(1)
# Only two counters are maintained.
