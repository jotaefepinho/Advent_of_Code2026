# Advent of Code 2026 - Day 10, Part 1

from collections import deque
from math import prod
import sys


def minimum_instructions(region):
    tiles = {(r, c): tile for r, row in enumerate(region.splitlines())
             for c, tile in enumerate(row) if tile != "#"}

    # Each robot has its own isolated maze with one shelter, so the
    # shortest routes cannot interfere and their lengths simply add up.
    shelters = [p for p in tiles if tiles[p] == "S"]
    distance = {p: 0 for p in shelters}
    queue = deque(shelters)

    # Search backwards from all shelters at once. Each move costs one
    # instruction, so the first visit gives the shortest distance.
    while queue:
        r, c = queue.popleft()
        for neighbour in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if neighbour in tiles and neighbour not in distance:
                distance[neighbour] = distance[r, c] + 1
                queue.append(neighbour)

    return sum(distance[p] for p in tiles if tiles[p] == "@")


if __name__ == "__main__":
    regions = sys.stdin.read().strip().split("\n\n")
    print(prod(minimum_instructions(region) for region in regions))
