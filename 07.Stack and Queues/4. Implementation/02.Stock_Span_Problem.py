# QUESTION:
# Design a StockSpanner class that calculates the stock span
# for each incoming daily price.
#
# Stock span = Number of consecutive days ending today
# where the price was less than or equal to today's price.
#
# Example:
# Input:  [100, 80, 60, 70, 60, 75, 85]
# Output: [1, 1, 1, 2, 1, 4, 6]
#
# APPROACH:
# 1. Maintain a decreasing stack of (price, day_index).
# 2. For each new price, pop all previous prices <= current price.
# 3. The remaining stack top is the previous greater price.
# 4. Span = current index - previous greater index.
# 5. If no greater price remains, span = current index + 1.
# 6. Push the current price and index.


class StockSpanner:

    def __init__(self):
        self.stack = []
        self.day = 0

    def next(self, price: int) -> int:
        while self.stack and self.stack[-1][0] <= price:
            self.stack.pop()

        if self.stack:
            span = self.day - self.stack[-1][1]
        else:
            span = self.day + 1

        self.stack.append((price, self.day))
        self.day += 1

        return span


# CODE:
# stock = StockSpanner()
#
# prices = [100, 80, 60, 70, 60, 75, 85]
# result = [stock.next(price) for price in prices]
#
# print(result)
# Output: [1, 1, 1, 2, 1, 4, 6]


# TIME COMPLEXITY = O(1) AMORTIZED PER NEXT() CALL
# Each price is pushed once and popped at most once.
#
# SPACE COMPLEXITY = O(N)
# In the worst case, all prices remain in the stack.
