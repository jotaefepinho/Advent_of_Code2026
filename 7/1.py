# Advent of Code 2026 - Day 7, Part 1

from fractions import Fraction
from pathlib import Path
import sys

def find_shovel(lines):
    instructions = dict(line.strip().split(" is ", 1) for line in lines if line.strip())
    coordinates = {}

    # Follow only the instructions needed to locate the shovel.
    def locate(name):
        if name in coordinates:
            return coordinates[name]

        instruction = instructions[name]
        if instruction.startswith("at "):
            x, y = map(Fraction, instruction[3:].split(","))
        elif instruction.startswith("between "):
            first, second = instruction[8:].split(" and ")
            x1, y1 = locate(first)
            x2, y2 = locate(second)
            x, y = (x1 + x2) / 2, (y1 + y2) / 2
        else:
            offset, origin = instruction.split(" from ")
            dx, dy = map(int, offset.split(","))
            x, y = locate(origin)
            x, y = x + dx, y + dy

        coordinates[name] = x, y
        return coordinates[name]

    return locate("SHOVEL")


if __name__ == "__main__":
    x, y = find_shovel(sys.stdin)
    print(f"{x},{y}")
