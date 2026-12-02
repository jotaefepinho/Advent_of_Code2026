total = 0
file = input()

with open(file, 'r') as f:
    data = f.read().strip()

pattern = 'roygbv'
curr = 0

for i in data:
    curr += 1
    total += 1 

    while pattern[curr % 6] != i:
        curr += 1
        total += 1 

print(total)
