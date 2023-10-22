import fileinput

import numpy as np

#lines = list(fileinput.input(files="test.txt"))
lines = list(fileinput.input(files="input.txt"))

data = list()
for l in lines:
    l2 = l.strip()
    print(l2)
    d = list()
    for c in l2:
        d.append(int(c))
    data.append(d)

print(data)

max_x = len(data[0]) - 1
max_y = len(lines) - 1

print(max_x, max_y)

array_2 = np.array(data)


def neighbours(x1, y1):
    if x1 > 0:
        yield x1 - 1, y1
    if x1 < max_x:
        yield x1 + 1, y1
    if y1 > 0:
        yield x1, y1 - 1
    if y1 < max_y:
        yield x1, y1 + 1


total = 0

for y in range(0, max_y + 1):
    for x in range(0, max_x + 1):
        # print(f"x {x} y {y}")
        h = array_2[y,x]
        low = True
        for nx, ny in neighbours(x, y):
            if array_2[ny,nx] <= h:
                low = False
        if low:
            print(array_2[y,x], end="")
            risk = array_2[y,x] + 1
            total += risk
        else:
            print("x", end="", flush=True)
    print("")

print(list(neighbours(0, 0)))
print(f"Total: {total}")