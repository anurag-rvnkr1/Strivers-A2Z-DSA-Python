
# QUESTION:
# Buy once and sell once on a future day.
# Return the maximum possible profit.

# APPROACH:
# Track the minimum price encountered so far.
# Calculate the profit if we sell at the current price.


def max_profit(prices: list[int]) -> int:
    if len(prices) < 2:
        return 0

    minimum_price = prices[0]
    maximum_profit = 0

    for price in prices[1:]:
        maximum_profit = max(
            maximum_profit,
            price - minimum_price
        )

        minimum_price = min(minimum_price, price)

    return maximum_profit


# CODE:
if __name__ == "__main__":
    prices = [7, 1, 5, 3, 6, 4]

    print(max_profit(prices))
    # Expected output: 5


# TIME COMPLEXITY: O(n)
# SPACE COMPLEXITY: O(1)
