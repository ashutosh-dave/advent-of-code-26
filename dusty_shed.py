from collections import Counter
from functools import reduce
from operator import mul

with open("input.txt", "r") as file:
    ids = [int(line.strip()) for line in file if line.strip()]

frequency = Counter(ids)

top_three = frequency.most_common(3)

answer = reduce(mul, (id for id, count in top_three), 1)

print("Top 3 IDs:", top_three)
print("Answer:", answer)
