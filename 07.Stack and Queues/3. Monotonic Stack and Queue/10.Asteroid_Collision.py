# QUESTION:
# Given an array of asteroids moving in a straight line,
# simulate all collisions and return the surviving asteroids.
#
# Positive value = moving right.
# Negative value = moving left.
# Absolute value = asteroid size.
#
# Example:
# Input:  [5, 10, -5]
# Output: [5, 10]
#
# APPROACH:
# 1. Use a stack to store surviving asteroids.
# 2. A collision can occur only when:
#    - Stack top is moving right.
#    - Current asteroid is moving left.
# 3. Compare their absolute sizes:
#    - Smaller asteroid explodes.
#    - Equal sizes: both explode.
#    - Larger asteroid survives.
# 4. Continue checking while collisions are possible.
# 5. Return the remaining stack.

def asteroid_collision(asteroids: list[int]) -> list[int]:
    stack = []

    for asteroid in asteroids:
        alive = True

        while (
            alive
            and stack
            and stack[-1] > 0
            and asteroid < 0
        ):
            if stack[-1] < abs(asteroid):
                stack.pop()

            elif stack[-1] == abs(asteroid):
                stack.pop()
                alive = False

            else:
                alive = False

        if alive:
            stack.append(asteroid)

    return stack

# CODE:
# print(asteroid_collision([5, 10, -5]))
# Output: [5, 10]
#
# print(asteroid_collision([8, -8]))
# Output: []
#
# print(asteroid_collision([10, 2, -5]))
# Output: [10]
#
# print(asteroid_collision([-2, -1, 1, 2]))
# Output: [-2, -1, 1, 2]

# TIME COMPLEXITY = O(N)
# Each asteroid is pushed once and popped at most once.
#
# SPACE COMPLEXITY = O(N)
# Stack stores surviving asteroids.
