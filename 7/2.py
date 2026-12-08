# Advent of Code 2026 - Day 7, Part 2

from fractions import Fraction
from pathlib import Path


def find_x(lines):
    pivots = {}

    # Each instruction is a linear equation with the same coefficients for x and y.
    for line in lines:
        if not line.strip():
            continue
        name, instruction = line.strip().split(" is ", 1)
        terms = [(name, 1)]
        x = y = Fraction(0)
        if instruction.startswith("at "):
            x, y = map(Fraction, instruction[3:].split(","))
        elif instruction.startswith("between "):
            first, second = instruction[8:].split(" and ")
            terms = [(name, 2), (first, -1), (second, -1)]
        else:
            offset, origin = instruction.split(" from ")
            x, y = map(Fraction, offset.split(","))
            terms.append((origin, -1))

        coefficients = {}
        for location, coefficient in terms:
            coefficients[location] = coefficients.get(location, 0) + Fraction(coefficient)

        # Eliminate variables already isolated by earlier equations.
        for location, (substitution, px, py) in pivots.items():
            factor = coefficients.pop(location, 0)
            if factor:
                x -= factor * px
                y -= factor * py
                for other, coefficient in substitution.items():
                    coefficients[other] = coefficients.get(other, 0) - factor * coefficient

        coefficients = {location: value for location, value in coefficients.items() if value}
        if coefficients:
            location = next(iter(coefficients))
            factor = coefficients.pop(location)
            pivots[location] = (
                {other: value / factor for other, value in coefficients.items()},
                x / factor,
                y / factor,
            )

    # Substitute into X until only its coordinates remain.
    unresolved = {"X": Fraction(1)}
    x = y = Fraction(0)
    for location, (substitution, px, py) in pivots.items():
        factor = unresolved.pop(location, 0)
        if factor:
            x += factor * px
            y += factor * py
            for other, coefficient in substitution.items():
                unresolved[other] = unresolved.get(other, 0) - factor * coefficient

    if any(unresolved.values()):
        raise ValueError("The instructions do not uniquely locate X.")
    return x, y


if __name__ == "__main__":
    with Path(__file__).with_name("7.in").open() as file:
        x, y = find_x(file)
        print(f"{x},{y}")
