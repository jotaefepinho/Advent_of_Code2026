# Advent of Code 2026 - Day 8, Part 2

from math import isqrt
from pathlib import Path


def letter_at(seed, index):
    while index >= len(seed):
        # Step N ends after N * (N + 1) // 2 letters have been appended.
        appended = index - len(seed) + 1
        step = (isqrt(8 * appended + 1) - 1) // 2
        if step * (step + 1) // 2 < appended:
            step += 1

        # Map the offset in the reversed copy back to the original letter.
        offset = appended - 1 - step * (step - 1) // 2
        index = 2 * step - 2 - offset

    return seed[index]


def find_password(lines):
    parameters = dict(line.strip().split(": ", 1) for line in lines if line.strip())
    seed = parameters["Seed"]
    start = int(parameters["Password start"]) + 100_000_000_000_000 - 1
    end = start + int(parameters["Password length"])
    return "".join(letter_at(seed, index) for index in range(start, end))


if __name__ == "__main__":
    with Path(__file__).with_name("8.in").open() as file:
        print(find_password(file))
