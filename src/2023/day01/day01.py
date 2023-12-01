import fileinput

lines = list(fileinput.input(files="input.txt"))

sum = 0

values = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9",
          "zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]

# values = values[0:9]

print(values)

for l in lines:

    first = None
    last = None

    try:
        for i in range(0, len(l)):
            for j, v in enumerate(values):
                if first is None and l[i:].startswith(v):
                    first = j % 10
                    raise StopIteration
    except StopIteration:
        pass

    try:
        for i in range(len(l), -1, -1):
            for j, v in enumerate(values):
                if last is None and l[i:].startswith(v):
                    last = j % 10
                    raise StopIteration
    except StopIteration:
        pass

    n = first * 10 + last

    sum += n

print(sum)
