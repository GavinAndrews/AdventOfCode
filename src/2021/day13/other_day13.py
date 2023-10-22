import fileinput
from itertools import takewhile

lines = list(fileinput.input(files="input.txt"))
#lines = list(fileinput.input(files="test.txt"))
lines = list(map(str.strip, lines))



def cmp(a):
    return tuple(reversed(a))


def fold(axis, pivot, coord):
    if coord[axis] <= pivot: return coord
    if axis == 0: return (2*pivot-coord[0], coord[1])
    return (coord[0], 2*pivot-coord[1])


dots = [tuple(map(int, coord.split(','))) for coord in takewhile(bool, lines)]
folds = [(A[-1] == 'y', int(C)) for A,C in [l.split('=') for l in filter(lambda l : '=' in l,lines)]]

## PART A
dots = list(map(lambda c: fold(*folds[0], c), dots))
print(f"part A: {len(set(dots))}\n")

## PART B
print(f"part B:")
for f in folds[1:]:
    dots = list(map(lambda c: fold(*f, c), dots))

X, Y = 0, 0
for x, y in sorted(list(set(dots)), key=cmp):
    if y > Y: print()
    for i in range(x-X): print(' ', end='')
    print('#', end='')
    X, Y = x+1, y
print()