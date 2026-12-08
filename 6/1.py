# Advent of Code 2026 - Day 6, Part 1

from collections import defaultdict, deque
from pathlib import Path


def distances_from(start, connections):
    distances = {start: 0}
    queue = deque([start])

    # Breadth-first search finds the fewest wires needed to reach each light.
    while queue:
        light = queue.popleft()
        for neighbor in connections[light]:
            if neighbor not in distances:
                distances[neighbor] = distances[light] + 1
                queue.append(neighbor)

    return distances


def find_center(lines):
    connections = defaultdict(set)

    # Store each wire in both directions, including lights only listed on the right.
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

    # A one-light grid has no wires or corners.
    if len(connections) == 1:
        return next(iter(connections))

    # Only corner lights have two neighbors in a square grid.
    corners = [light for light in connections if len(connections[light]) == 2]
    corner_distances = [distances_from(corner, connections) for corner in corners]

    # Matching distances to adjacent corners put a light halfway along one axis.
    # Matching distances to all four corners put it halfway along both axes.
    for light in connections:
        if len({distances[light] for distances in corner_distances}) == 1:
            return light

    raise ValueError("The grid has no single center light.")


if __name__ == "__main__":
    with Path(__file__).with_name("6.in").open() as file:
        print(find_center(file))
