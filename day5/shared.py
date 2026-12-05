def backspace(curr):
    if curr == "0":
        return "0"
    return "0" if curr[:-1] == "" else curr[:-1]

def addNumber(numStr):
    def addNumberInner(curr):
        if len(curr) == 4:
            return curr
        return numStr if curr == "0" else curr + numStr
    return addNumberInner

def multipleNumber(num):
    def multipleNumberInner(curr):
        if len(str(int(curr) * num)) > 4:
            return curr
        return "0" if curr == "0" else str(int(curr) * num)
    return multipleNumberInner

def divideNumber(num):
    return lambda curr: "0" if curr == "0" else str(int(curr) // num)

def toOct(curr):
    retVal = oct(int(curr))[2:]
    return retVal if len(retVal) <= 4 else curr

def replace(fromStr, toStr):
    return lambda curr: curr.replace(fromStr, toStr)

# Sample Buttons
sampleButtons = [addNumber("9"), multipleNumber(9), divideNumber(2), replace("1", "9"), toOct, backspace]
