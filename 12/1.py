# Advent of Code 2026 - Day 12

from heapq import heappop, heappush
from math import inf
import sys


directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def room_distances(grid, rooms):
    middle = len(grid) // 2
    doors = [(middle + dr * middle, middle + dc * middle, side)
             for side, (dr, dc) in enumerate(directions)]

    # In these schematics all openings except the middle one on each
    # side lead to dead ends. Keep just the distances between those four.
    paths = []
    for start in doors:
        distance = {start: 0}
        queue = [(0, start)]
        while queue:
            steps, position = heappop(queue)
            if steps != distance[position]:
                continue

            r, c, entry = position
            for side, cost in rooms[grid[r][c]][entry]:
                dr, dc = directions[side]
                neighbour = (r + dr, c + dc, side ^ 1)
                if steps + cost + 1 < distance.get(neighbour, inf):
                    distance[neighbour] = steps + cost + 1
                    if 0 <= r + dr < len(grid) and 0 <= c + dc < len(grid):
                        heappush(queue, (steps + cost + 1, neighbour))

        # The search takes one extra step out of the room at each exit.
        exits = []
        for r, c, side in doors:
            dr, dc = directions[side]
            outside = (r + dr, c + dc, side ^ 1)
            if outside in distance and (r, c, side) != start:
                exits.append((side, distance[outside] - 1))
        paths.append(exits)

    return paths


def fewest_steps(schematic, expansions=8):
    recursive = {}
    mundane = {}
    for block in schematic.strip().split("\n\n\n"):
        header, template, grid = block.split("\n\n")
        name = header.split('"')[1]
        recursive[name] = template.splitlines()
        mundane[name] = grid.splitlines()

    # Treat each floor tile as a room with zero distance between its sides.
    floor = [[(j, 0) for j in range(4) if i != j] for i in range(4)]
    tiles = {".": floor, "#": [[], [], [], []]}
    rooms = {name: room_distances(grid, tiles) for name, grid in mundane.items()}

    # The initial deployment of T adds one level before the expansions.
    for _ in range(expansions + 1):
        rooms = {name: room_distances(grid, rooms) for name, grid in recursive.items()}

    return dict(rooms["T"][2])[3]


if __name__ == "__main__":
    print(fewest_steps(sys.stdin.read()))
