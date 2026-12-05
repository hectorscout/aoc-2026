def getInput(inputFile):
    with open(inputFile, "r") as file:
        input = file.read()
    grid = input.strip().split("\n")

    return grid
