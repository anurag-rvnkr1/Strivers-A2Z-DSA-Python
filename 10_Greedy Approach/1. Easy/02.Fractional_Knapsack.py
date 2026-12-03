# QUESTION:
# Given values and weights of N items and a knapsack capacity W,
# maximize the total value.
#
# Unlike 0/1 Knapsack, fractions of items may be selected.
#
# Example:
# Values  = [60, 100, 120]
# Weights = [10, 20, 30]
# Capacity = 50
#
# Output: 240.0
#
# APPROACH:
# 1. Calculate value-to-weight ratio for each item.
# 2. Sort items by ratio in descending order.
# 3. Pick complete items while capacity allows.
# 4. If the next item does not fit, take the required fraction.
# 5. Stop when capacity becomes zero.


def fractional_knapsack(
    capacity: float,
    items: list[tuple[float, float]]
) -> float:
    """
    items contains (value, weight) pairs.
    """

    if capacity < 0:
        raise ValueError("Capacity cannot be negative")

    for value, weight in items:
        if weight <= 0:
            raise ValueError("Item weights must be positive")
        if value < 0:
            raise ValueError("Item values cannot be negative")

    # Highest value-to-weight ratio first.
    items_sorted = sorted(
        items,
        key=lambda item: item[0] / item[1],
        reverse=True
    )

    total_value = 0.0

    for value, weight in items_sorted:

        if capacity == 0:
            break

        if weight <= capacity:
            total_value += value
            capacity -= weight

        else:
            fraction = capacity / weight
            total_value += value * fraction
            capacity = 0

    return total_value


# CODE:
# items = [
#     (60, 10),
#     (100, 20),
#     (120, 30)
# ]
#
# print(fractional_knapsack(50, items))  # 240.0
#
# print(fractional_knapsack(10, [(500, 30)]))
# Output: 166.66666666666666
#
# print(fractional_knapsack(0, items))  # 0.0


# TIME COMPLEXITY = O(N log N)
# Sorting by value-to-weight ratio dominates.
#
# SPACE COMPLEXITY = O(N)
# Sorted copy of items.
