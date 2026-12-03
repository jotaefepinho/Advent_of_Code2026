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

        # Maximum size of squares starting at this point is whatever's left in both directions
        max_size = min(rows - r, cols - c)

        for size in range(1, max_size):
            if (grid[r][c + size] == "#" and
                grid[r + size][c] == "#" and
                grid[r + size][c + size] == "#"):
                count += 1

print(count)
