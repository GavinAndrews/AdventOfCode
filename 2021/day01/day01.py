import fileinput

lines = list(fileinput.input(files="input.txt"))
numbers = list(map(int, lines))

last = None

increasing = 0

for n in numbers:
    if last is not None and n > last:
        increasing += 1
    last = n

print(increasing)


def get_window(numbers):
    for index2 in range(1, len(numbers) - 1):
        yield numbers[index2 - 1] + numbers[index2] + numbers[index2 + 1]


window = list(get_window(numbers))
increasing = 0
last = None

for n in window:
    if last is not None and n > last:
        increasing += 1
    last = n

print(increasing)
