from shared import backspace, addNumber, multipleNumber, toOct, replace, divideNumber
from input import inputButtons

buttons = inputButtons

numbers = set(["0"])

while True:
    startCount = len(numbers)
    for number in set(numbers):
        for button in buttons:
            result = button(number)
            numbers.add(result)
    if startCount == len(numbers):
        break

print(sum([int(number) for number in numbers]))