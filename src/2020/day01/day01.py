import fileinput
import itertools

lines = list(fileinput.input(files="input.txt"))
numbers = list(map(int, lines))

for (x,y) in itertools.combinations(numbers, 2):
    if (x+y) == 2020:
        print(f"{x} {y} {x*y}")
        break


for (x,y,z) in itertools.combinations(numbers, 3):
    if (x+y+z) == 2020:
        print(f"{x} {y} {z} {x*y*z}")
        break
