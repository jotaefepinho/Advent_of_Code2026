# Advent of Code 2026 - Day 8, Part 1

from pathlib import Path


def find_password(lines):
    parameters = dict(line.strip().split(": ", 1) for line in lines if line.strip())
    letters = list(parameters["Seed"])
    start = int(parameters["Password start"]) - 1
    end = start + int(parameters["Password length"])

    step = 1
    while len(letters) < end:
        # Step N starts at index N - 1 and copies N letters.
        offset = step - 1
        letters.extend(reversed(letters[offset:offset + step]))
        step += 1

    return "".join(letters[start:end])


if __name__ == "__main__":
    with Path(__file__).with_name("8.in").open() as file:
        print(find_password(file))
