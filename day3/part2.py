import shared

# inputFile = "sample2.7.txt"
inputFile = "input.txt"

grid = shared.getInput(inputFile)

width = len(grid)
height = len(grid[1])

count = 0

# This is sloooow O(n^4)?, but it does work
for i in range(0, width):
    for j in range(0, height):
        for k in range(1, width):
            for l in range(0, height):
                if j+k-l >= 0 and j-l >=0 and i+l < width and j+k < height and i+k+l < height and i+k < width:
                    if grid[i][j] == "#" and grid[i+l][j+k] == "#" and grid[i+k+l][j+k-l] == "#" and grid[i+k][j-l] == '#':
                        count += 1

print(count)