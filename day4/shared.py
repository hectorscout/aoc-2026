def getInput(inputFile):
    with open(inputFile, "r") as file:
        input = file.read()
    return input.strip().split("\n")

