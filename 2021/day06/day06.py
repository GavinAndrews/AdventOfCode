import fileinput

import re

#lines = list(fileinput.input(files="test.txt"))
lines = list(fileinput.input(files="input.txt"))
numbers = list(map(lambda n : int(n), lines[0].strip().split(",")))
print(numbers)

populations = [ 0, 0, 0, 0, 0, 0, 0, 0, 0 ]

for n in numbers:
    populations[n] += 1

print(populations)


def move_one_day(populations):
    populations2 = [ populations[1], populations[2], populations[3], populations[4], populations[5], populations[6], populations[7]+populations[0], populations[8], populations[0]]
    return populations2


part = 2

limit = 80 if part == 1 else 256

for i in range(1, limit+1):
    print(f"Day {i}, Population: {populations}, Total {sum(populations)}")
    populations = move_one_day(populations)

print(sum(populations))