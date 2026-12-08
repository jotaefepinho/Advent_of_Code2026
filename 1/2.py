from collections import Counter
import math
import sys

x = [int(line) for line in sys.stdin]

cnt = Counter(x)

top3 = [id for id, _ in cnt.most_common()[-3:][::-1]]

print(top3)
print(math.prod(top3))
