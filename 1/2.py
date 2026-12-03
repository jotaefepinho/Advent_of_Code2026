from collections import Counter
import math

with open('input1.txt') as f:
    x = [int(line) for line in f]

cnt = Counter(x)

top3 = [id for id, _ in cnt.most_common()[-3:][::-1]]

print(top3)
print(math.prod(top3))
