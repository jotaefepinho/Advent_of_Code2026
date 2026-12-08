# Advent of Code 2026 - Day 6, Part 2

from collections import defaultdict, deque
from itertools import product
from pathlib import Path


def distances_from(start, connections):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        light = queue.popleft()
        for neighbor in connections[light]:
            if neighbor not in distances:
                distances[neighbor] = distances[light] + 1
                queue.append(neighbor)

    return distances


def find_coordinates(lines, anchors, target):
    connections = defaultdict(set)

    # Store each wire in both directions, as in Part 1.
    for line in lines:
        if not line.strip():
            continue
        light, neighbors = line.strip().split("-")
        adjacent = connections[light]
        if not neighbors:
            continue
        for neighbor in neighbors.split(","):
            adjacent.add(neighbor)
            connections[neighbor].add(light)

    corners = [light for light in connections if len(connections[light]) == 2]
    from_origin = distances_from(corners[0], connections)
    next_corner = min(corners[1:], key=from_origin.__getitem__)
    side = from_origin[next_corner]
    from_next = distances_from(next_corner, connections)

    # The distances to (0, 0) and (side, 0) are x + y and side - x + y.
    positions = {}
    for light in connections:
        x = (from_origin[light] - from_next[light] + side) // 2
        positions[light] = (x, from_origin[light] - x)

    # Swapping axes and changing their signs covers every rotation and flip.
    # The first anchor fixes the translation for each orientation.
    first = next(iter(anchors))
    absolute_x, absolute_y = anchors[first]
    for swap, sign_x, sign_y in product((False, True), (1, -1), (1, -1)):
        oriented = {}
        for light in (*anchors, target):
            x, y = positions[light]
            if swap:
                x, y = y, x
            oriented[light] = (sign_x * x, sign_y * y)

        first_x, first_y = oriented[first]
        offset_x = absolute_x - first_x
        offset_y = absolute_y - first_y
        translated = {
            light: (x + offset_x, y + offset_y)
            for light, (x, y) in oriented.items()
        }
        if all(translated[light] == point for light, point in anchors.items()):
            return translated[target]

    raise ValueError("No grid orientation matches the anchor coordinates.")


if __name__ == "__main__":
    anchors = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    with Path(__file__).with_name("6.in").open() as file:
        x, y = find_coordinates(file, anchors, "2026")
        print(f"{x},{y}")
