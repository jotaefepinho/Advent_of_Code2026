# Advent of Code 2026 - Day 5

from collections import deque

with open("5.in", "r") as file:
    buttons = file.read().split()

# Remove the square brackets from each button
buttons = [button[1:-1] for button in buttons]


# Function to calculate the result of pressing a button
def press_button(number, button):

    # Multiply the number
    if button.startswith("*"):
        return number * int(button[1:])

    # Divide the number (rounding down)
    elif button.startswith("/"):
        return number // int(button[1:])

    # Replace all instances of A with B
    elif "->" in button:
        a, b = button.split("->")
        return int(str(number).replace(a, b))

    # Convert the number to its octal representation
    elif button == "oct":
        return int(oct(number)[2:])

    # Remove the last digit
    elif button == "bksp":
        return number // 10

    # Append the digits to the number
    else:
        return int(str(number) + button)


# Initially, the microwave displays 0
all_numbers = {0}

# Queue of numbers that we still need to explore
queue = deque([0])

# Keep exploring until there are no new numbers
while queue:

    # Get the next number from the queue
    number = queue.popleft()

    # Try every available button
    for button in buttons:

        result = press_button(number, button)

        # Ignore results that exceed four digits
        if result > 9999:
            continue

        # Check if we have already reached this number
        if result not in all_numbers:

            # Add the new number to the set
            all_numbers.add(result)

            # Add the new number to the queue to explore later
            queue.append(result)

# Calculate the sum of all distinct reachable numbers
answer = sum(all_numbers)

print(answer)
