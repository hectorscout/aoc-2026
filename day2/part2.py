import shared

# inputFile = "sample.txt"
inputFile = "input.txt"

sortOrder = {"r": 0, "v": 1, "b": 2, "g": 3, "y": 4, "o": 5}

longerProgram = sorted(shared.getProgram(inputFile), key=lambda x: sortOrder[x])

print(shared.distanceForProgram(longerProgram))
