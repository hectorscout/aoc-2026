import shared

# inputFile = "sample.txt"
inputFile = "input.txt"
with open(inputFile, "r") as file:
    input = file.read()

replacements = str.maketrans({'\n': ''});
barcode = input.translate(replacements)

options = ['r', 'o', 'y', 'g', 'b', 'v']

def splitbarcode(segLength, code):
    segments = []
    cur = 0
    while cur < len(code):
        if cur+segLength < len(code):
            segments.append(code[cur: cur+segLength])
        else:
            segments.append(code[cur:])
        cur += segLength
    return segments

for commandCount in range(8, len(barcode)):
    codeSegments = splitbarcode(commandCount, barcode)
    for i in range(0, commandCount):
        cur = ""
        matched = True
        for segment in codeSegments:
            if i >= len(segment):
                continue
            if segment[i] == "?":
                continue
            if cur == "":
                cur = segment[i]
                continue
            if cur != segment[i]:
                matched = False
                break
        if not matched:
            break
    if matched:
        print("found it: ", commandCount)
