# Advent of Code 2026 - Day 9, Part 2

import sys

DIRECTIONS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
OPPOSITE = {"U": "D", "D": "U", "L": "R", "R": "L"}
CONNECTIONS = {"|": "UD", "-": "LR", "F": "DR", "7": "DL", "L": "UR", "J": "UL", ".": "UDLR"}
PRINT_TIME = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def print_time(lines):
    board = [line.strip() for line in lines if line.strip()]
    tiles = {(r, c): CONNECTIONS[tile] for r, row in enumerate(board)
             for c, tile in enumerate(row) if tile != "#"}

    # Keep an edge only if both tiles can connect across it.
    possible = {p: set() for p in tiles}
    for (r, c), directions in tiles.items():
        for direction in directions:
            dr, dc = DIRECTIONS[direction]
            q = r + dr, c + dc
            if OPPOSITE[direction] in tiles.get(q, ""):
                possible[r, c].add(q)

    fixed = {p: set() for p in tiles}
    # Each open path maps its two ends to each other. Initially every
    # tile is a path of length zero, with both ends at the same tile.
    other = {p: p for p in tiles}
    pending = list(tiles)
    while pending:
        p = pending.pop()
        if len(possible[p]) != 2:
            continue

        # Both remaining edges are required. Join the paths at p and q.
        for q in possible[p] - fixed[p]:
            fixed[p].add(q)
            fixed[q].add(p)
            a, b = other[p], other[q]
            if len(fixed[p]) == 2:
                del other[p]
            if len(fixed[q]) == 2:
                del other[q]
            if a == q:
                assert not other
                break
            other[a], other[b] = b, a

            # A tile with two fixed edges cannot accept any others.
            for end in (p, q):
                if len(fixed[end]) == 2:
                    for neighbour in possible[end] - fixed[end]:
                        possible[neighbour].remove(end)
                        pending.append(neighbour)
                    possible[end] = fixed[end].copy()

            # Joining the new ends would close a smaller loop while
            # other paths still exist. Exclude that edge at both ends.
            if len(other) > 2 and b in possible[a] and b not in fixed[a]:
                possible[a].remove(b)
                possible[b].remove(a)
                pending.extend((a, b))

    if other:
        raise ValueError("Could not deduce a single circuit")

    costs = {CONNECTIONS[tile]: cost for tile, cost in PRINT_TIME.items()}
    total = 0
    for (r, c), neighbours in fixed.items():
        shape = "".join(d for d, (dr, dc) in DIRECTIONS.items() if (r + dr, c + dc) in neighbours)
        total += costs[shape] * (1 + r + 1000 * c)
    return total


if __name__ == "__main__":
    print(print_time(sys.stdin))
