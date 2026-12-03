grid = []

# Read all lines from the input
with open("3.in") as f:
    for line in f:
        if line.strip():
            grid.append(line.strip())

# Size of matrix is number of rows (lines) x number of columns (chars in each line)
rows = len(grid)
cols = len(grid[0])

# Start count at 0
count = 0

for r in range(rows):
    for c in range(cols):
        # Ignore all grounds
        if grid[r][c] != "#":
            continue

        #    ........       ........
        #    ..A.....       ..AB....
        #    .C.B.... <-----..CD....
        #    ..D.....       ........
        #    ........       ........
        # A = (r,     c)      Starting point
        # B = (r + 1, c + 1)  Move down-right
        # C = (r + 1, c - 1)  Move down-left (90° rotation)
        # D = (r + 2, c)      Combine both displacements
        #
        # By testing all dr >= 0 and dc > 0, we generate every
        # possible square size and orientation exactly once.
        # Count the square if all four corners contain '#'.
        for dr in range(rows - r):
            for dc in range(1, cols - c):
                r1, c1 = r + dr, c + dc
                r2, c2 = r + dc, c - dr
                r3, c3 = r + dr + dc, c + dc - dr

                if r3 >= rows or c2 < 0:
                    continue

                if (grid[r1][c1] == "#" and
                    grid[r2][c2] == "#" and
                    grid[r3][c3] == "#"):
                    count += 1

print(count)
