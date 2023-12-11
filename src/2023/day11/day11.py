import fileinput
import itertools

part = 1

class Point:
    def __init__(self, x, y) -> None:
        self.x = x
        self.y = y

    def __hash__(self) -> int:
        return self.x * 1024 + self.y

    def __eq__(self, o: object) -> bool:
        return o.x == self.x and o.y == self.y

    def __str__(self) -> str:
        return f"Point {self.x},{self.y}"


lines = list(fileinput.input(files="input.txt"))

n = len(lines[0].strip())
row_counts = [0] * n
column_counts = [0] * n

for y, l in enumerate(lines):
    l = l.strip()
    for x, c in enumerate(l):
        if c == "#":
            column_counts[x] += 1
            row_counts[y] += 1

row_adjust = [0] * n
column_adjust = [0] * n

seen_row = 0
seen_column = 0

extra_width = 1000000 - 1 if part == 2 else 1

for i in range(n):
    row_adjust[i] = i + seen_row
    column_adjust[i] = i + seen_column
    if row_counts[i] == 0:
        seen_row += extra_width
    if column_counts[i] == 0:
        seen_column += extra_width

#print(row_adjust)
#print(column_adjust)

points = list()

for y, l in enumerate(lines):
    l = l.strip()
    for x, c in enumerate(l):
        if c == "#":
            points.append(Point(column_adjust[x], row_adjust[y]))


def manhattan_distance(point1, point2):
    return abs(point1.x - point2.x) + abs(point1.y - point2.y)


sum = 0

for p, q in itertools.combinations(points, 2):
    d = manhattan_distance(p, q)
    #print(f"{p} {q} {d}")
    sum += d

print(sum)
