# QUESTION:
# Implement three bitwise operations:
#
# 1. getXOR(a, b):
#    Return XOR of a and b.
#
# 2. getBit(c, d):
#    Return the c-th bit of d.
#
# 3. setBit(e, f):
#    Set the e-th bit of f and return the result.
#
# Bit positions are zero-indexed from the right.


# APPROACH:
# XOR: Use ^
# Get bit: Right shift and AND with 1.
# Set bit: OR with a mask containing 1 at the required position.


def getXOR(a: int, b: int) -> int:
    return a ^ b


def getBit(c: int, d: int) -> int:
    if c < 0:
        raise ValueError("Bit position cannot be negative")

    return (d >> c) & 1


def setBit(e: int, f: int) -> int:
    if e < 0:
        raise ValueError("Bit position cannot be negative")

    return f | (1 << e)


# CODE:
# print(getXOR(5, 3))  # 6
# print(getBit(2, 5))  # 1: binary 101
# print(getBit(1, 5))  # 0
# print(setBit(1, 5))  # 7: binary 111
# print(setBit(2, 5))  # 5: already set


# TIME COMPLEXITY:
# getXOR(): O(1)
# getBit(): O(1)
# setBit(): O(1)

# SPACE COMPLEXITY:
# O(1) auxiliary space.
