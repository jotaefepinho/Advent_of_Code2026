# Advent of Code 2026 - Day 5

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
numbers = {0}

# Keep track of all the distinct numbers we can reach
all_numbers = {0}

# We can press at most 3 buttons
for _ in range(3):

    new_numbers = set()

    # Try every button for every currently reachable number
    for number in numbers:
        for button in buttons:

            result = press_button(number, button)
            new_numbers.add(result)

    # Add the new numbers to the set of all reachable numbers
    all_numbers.update(new_numbers)

    # Use the new numbers for the next button press
    numbers = new_numbers

# Calculate the sum of all distinct reachable numbers
answer = sum(all_numbers)

print(answer)
