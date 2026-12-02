import math

inputFile = "sample1.txt"
# inputFile = "input.txt"
with open(inputFile, "r") as file:
    content = file.read()

numbers = content.strip().split("\n")

d = {}
for num in numbers:
    d[num] = d[num] + 1 if num in d else 1

part1 = dict(sorted(d.items(), key=lambda item: item[1], reverse=True))
part2 = dict(sorted(d.items(), key=lambda item: item[1]))

print("Part 1", math.prod(map(int, list(part1.keys())[:3])))
print("Part 2", math.prod(map(int, list(part2.keys())[:3])))