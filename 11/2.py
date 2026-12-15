# Advent of Code 2026 - Day 11, Part 2

from functools import cache
from math import inf
import sys


def count_locations(lines):
    program = []
    for line in lines:
        if not line.strip():
            continue

        instruction, _, condition = line.partition(" if ")
        _, _, left, operation, right = instruction.split()
        value = int(right if operation == "+" else left)

        low, high = -inf, inf
        if condition:
            _, comparison, limit = condition.split()
            if comparison == "<":
                high = int(limit) - 1
            else:
                low = int(limit) + 1

        program.append((operation, value, low, high))

    # Count the values up to a given limit that finish at 2026.
    # Subtracting two counts gives the answer for any interval.
    @cache
    def count(i, limit):
        if limit == -inf:
            return 0
        if i == len(program):
            return int(limit >= 2026)

        operation, value, low, high = program[i]
        if limit < low:
            return count(i + 1, limit)

        # Values outside the condition pass through unchanged.
        total = count(i + 1, low - 1)
        if limit > high:
            total += count(i + 1, limit) - count(i + 1, high)

        # Both operations map consecutive integers to consecutive integers.
        # Subtraction also reverses the order of the endpoints.
        high = min(high, limit)
        if operation == "+":
            low, high = low + value, high + value
        else:
            low, high = value - high, value - low

        return total + count(i + 1, high) - count(i + 1, low - 1)

    return count(0, inf)


if __name__ == "__main__":
    print(count_locations(sys.stdin))
