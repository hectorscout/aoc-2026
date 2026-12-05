import shared

# brute force :-/

# inputFile = "sample.txt"
inputFile = "input.txt"
allBarcodes = shared.getInput(inputFile)
counts = {}
for barcode in allBarcodes:
    counts[barcode] = counts[barcode] + 1 if barcode in counts else 1
barcodes = set(allBarcodes)

options = ['r', 'o', 'y', 'g', 'b', 'v']

def checkForMatch(pattern, code):
    patternLen = len(pattern)
    for index, c in enumerate(code):
        if c != "?" and c != pattern[index % patternLen]:
            return False
    return True
            
patterns = list(options)

lengths = [len(x) for x in barcodes]
lengths.sort()

commandCount = 0
for level in range(0, 7):
    for i in range(0, len(patterns)):
        for option in options:
            patterns.append(patterns[i] + option)

for pattern in patterns:
    for code in list(barcodes):
        if checkForMatch(pattern, code):
            commandCount += len(pattern) * counts[code]
            barcodes.remove(code)
            if len(barcodes) == 0:
                break
    if len(barcodes) == 0:
        break

print('commandCount: ', commandCount)
