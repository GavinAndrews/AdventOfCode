import fileinput

import re

lines = list(fileinput.input(files="test.txt"))
#lines = list(fileinput.input(files="input.txt"))
lines = list(map(lambda l: l.strip(), lines))

vents = list()

for line in lines:
    z = re.match("(\d+),(\d+) -> (\d+),(\d+)", line)
    parts = list(map(lambda s: int(s), z.groups()))
    vents.append(parts)

vert_or_horiz_vents = list(filter(lambda v: v[0] == v[2] or v[1] == v[3], vents))

# print(vents)
# print(vert_or_horiz_vents)

points = {}
points[(1, 2)] = "fred"


# print(points)


def expand_line(v):
    x1, y1 = v[0], v[1]
    x2, y2 = v[2], v[3]
    p = list()

    if x1 == x2:
        dx = 0
    else:
        dx = 1 if x2 > x1 else -1

    if y1 == y2:
        dy = 0
    else:
        dy = 1 if y2 > y1 else -1

    x, y = x1, y1

    while True:
        p.append((x, y))
        if x == x2 and y == y2:
            break
        x += dx
        y += dy
    return p



for part in range(1, 2+1):

    points = {}
    candidate = vert_or_horiz_vents if part == 1 else vents

    for v in candidate:
        #print(v)
        for p in expand_line(v):
            if p in points:
                points[p] = points[p] + 1
            else:
                points[p] = 1

    #print(points)

    count = 0
    for k, v in points.items():
        if v > 1:
            count += 1
    print(count)
