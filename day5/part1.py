from input import inputButtons

buttons = inputButtons

numbers = set(["0"])

for i in range(0, 3):
    for number in set(numbers):
        for button in buttons:
            result = button(number)
            numbers.add(result)

print(sum([int(number) for number in numbers]))