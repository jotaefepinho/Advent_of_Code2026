total = 0
file = input()

with open(file, 'r') as f:
    data = f.read().strip()

pattern = 'roygbv'
order_map = {char: i for i, char in enumerate('rvbgyo')}

result = "".join(sorted(data, key = order_map.get))

curr = 0

for i in result:
    curr += 1
    total += 1 

    while pattern[curr % 6] != i:
        curr += 1
        total += 1 

print(total)
