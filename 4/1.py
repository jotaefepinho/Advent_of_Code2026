def min_instructions(barcode):
    n = len(barcode)

    # Try every possible pattern length, starting with the shortest
    for length in range(1, n + 1):
        pattern = ["?"] * length
        valid = True

        for i, color in enumerate(barcode):

            # Ignore damaged colors
            if color == "?":
                continue

            # Find the corresponding position in the repeating pattern
            pos = i % length

            # If this position hasn't been assigned a color yet
            if pattern[pos] == "?":
                pattern[pos] = color

            # Check if two different colors occupy the same position
            elif pattern[pos] != color:
                valid = False
                break

        # The first valid pattern is also the shortest
        if valid:
            return length


# Read the puzzle input
with open("4.in", "r") as file:
    barcodes = file.read().splitlines()

total = 0

# Calculate the minimum number of instructions for each barcode
for barcode in barcodes:
    total += min_instructions(barcode)

print(total)
