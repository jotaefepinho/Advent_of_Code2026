# Advent of Code 2026 - Day 10, Part 2

from collections import deque
from heapq import heappop, heappush
from itertools import product
from math import inf, prod
import sys


def distances(goals, previous):
    # Work backwards from the shelters. A robot could have moved here
    # or stayed here because the instruction pointed into a wall.
    distance = {goals: 0}
    queue = deque([goals])
    while queue:
        state = queue.popleft()
        for parents in previous:
            # All robots must have received the same instruction.
            for before in product(*(parents[p] for p in state)):
                if before not in distance:
                    distance[before] = distance[state] + 1
                    queue.append(before)
    return distance


def minimum_instructions(region):
    tiles = {(r, c): tile for r, row in enumerate(region.splitlines())
             for c, tile in enumerate(row) if tile != "#"}
    positions = {p: i for i, p in enumerate(tiles)}
    start = tuple(positions[p] for p in tiles if tiles[p] == "@")
    goals = tuple(positions[p] for p in tiles if tiles[p] == "S")

    # The mazes are isolated and ordered left to right. Precompute each
    # broadcast for every tile, including shelters, which robots can leave.
    moves = []
    previous = []
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        move = []
        parents = [[] for p in tiles]
        for (r, c), i in positions.items():
            j = positions.get((r + dr, c + dc), i)
            move.append(j)
            parents[j].append(i)
        moves.append(move)
        previous.append(parents)

    # Solve small groups exactly. The full broadcast must take at least
    # as long as the slowest group, since they all hear the same commands.
    # Limit the lookup tables to roughly 100,000 combinations each.
    maze_size = len(tiles) // len(start)
    size = 1
    while size < len(start) and maze_size ** (size + 1) <= 100_000:
        size += 1
    groups = [(i, distances(goals[i:i + size], previous))
              for i in range(0, len(start), size)]

    def estimate(state):
        return max(distance.get(state[i:i + size], inf) for i, distance in groups)

    # A* explores the most promising positions first. The lower bound
    # guarantees that the first complete solution popped is optimal.
    best = {start: 0}
    queue = [(estimate(start), 0, start)]
    while queue:
        _, steps, state = heappop(queue)
        if state == goals:
            return steps
        if steps != best[state]:
            continue
        for move in moves:
            after = tuple(move[p] for p in state)
            if after not in best or steps + 1 < best[after]:
                remaining = estimate(after)
                if remaining == inf:
                    continue
                best[after] = steps + 1
                heappush(queue, (steps + 1 + remaining, steps + 1, after))
    raise ValueError("No broadcast can reach all shelters")


if __name__ == "__main__":
    regions = sys.stdin.read().strip().split("\n\n")
    print(prod(minimum_instructions(region) for region in regions))
