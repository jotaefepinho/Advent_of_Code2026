# Advent of Code 2026 - Day 9, Part 1

import sys

DIRECTIONS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
OPPOSITE = {"U": "D", "D": "U", "L": "R", "R": "L"}
CONNECTIONS = {"|": "UD", "-": "LR", "F": "DR", "7": "DL", "L": "UR", "J": "UL", "#": ""}
PRINT_TIME = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def print_time(lines):
    board = [list(line.strip()) for line in lines if line.strip()]
    height, width = len(board), len(board[0])
    pending = [(r, c) for r in range(height) for c in range(width) if board[r][c] == "."]

    while pending:
        r, c = pending.pop()
        if board[r][c] != ".":
            continue

        # A known neighbour must agree on the shared edge. Treat the border
        # as an obstruction and leave edges to damaged neighbours undecided.
        shapes = list(PRINT_TIME)
        neighbours = []
        for direction, (dr, dc) in DIRECTIONS.items():
            nr, nc = r + dr, c + dc
            tile = board[nr][nc] if 0 <= nr < height and 0 <= nc < width else "#"
            if tile == ".":
                neighbours.append((nr, nc))
                continue

            connects = OPPOSITE[direction] in CONNECTIONS[tile]
            shapes = [shape for shape in shapes if (direction in CONNECTIONS[shape]) == connects]

        # Only adjacent damaged traces gain information from this repair.
        if len(shapes) == 1:
            board[r][c] = shapes[0]
            pending.extend(neighbours)

    return sum(PRINT_TIME[tile] * (1 + r + 1000 * c)
               for r, row in enumerate(board)
               for c, tile in enumerate(row) if tile in PRINT_TIME)


if __name__ == "__main__":
    print(print_time(sys.stdin))
