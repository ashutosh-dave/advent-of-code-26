
from collections import Counter
from math import prod

with open("input.txt") as f:
    numbers = [int(line) for line in f if line.strip()]

frequencies = Counter(numbers)
top_three = frequencies.most_common(3)

print("Total entries:", len(numbers))
print("Unique IDs:", len(frequencies))
print("Top 3:", top_three)
print("AoC Answer:", prod(number for number, _ in top_three))
