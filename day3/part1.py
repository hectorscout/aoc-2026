import shared

inputFile = "sample5.txt"
# inputFile = "input.txt"

grid = shared.getInput(inputFile)
print(grid)


width = len(grid)
height = len(grid[1])

count = 0

for i in range(0, width):
    for j in range(0, height):
        for k in range(1, width):
            if (i + k) < width and (j + k) < height:
                if grid[i][j] == "#" and grid[i+k][j] == "#" and grid[i+k][j+k] == "#" and grid[i][j+k] == '#':
                        count += 1

print(count)