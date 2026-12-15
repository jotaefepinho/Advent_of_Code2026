# Advent of Code 2026 - Day 11, Part 1

import sys


def location_id(lines):
    acc = 2026
    for line in lines:
        if not line.strip():
            continue

        instruction, _, condition = line.partition(" if ")

        # Each condition uses the value left by the previous instruction.
        if condition:
            _, comparison, limit = condition.split()
            if comparison == "<" and acc >= int(limit):
                continue
            if comparison == ">" and acc <= int(limit):
                continue

        _, _, left, operation, right = instruction.split()
        if operation == "+":
            acc += int(right)
        else:
            acc = int(left) - acc

    return acc


if __name__ == "__main__":
    print(location_id(sys.stdin))
