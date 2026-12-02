def getProgram(inputFile):
    with open(inputFile, "r") as file:
        program = list(file.read())
    return program

def distanceForProgram(program):
    positions = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    current = "r"
    moved = 0

    for next in program:
        if next == current:
            moved += 6
        elif positions[next] > positions[current]:
            moved += positions[next] - positions[current]
        else:
            moved += 6 - positions[current] + positions[next]
        current = next
    return moved
