import fileinput

lines = list(fileinput.input(files="input.txt"))
# lines = list(fileinput.input(files="example1.txt"))

rows = []
width = 0
height = 0

for line in lines:
    this_line = line.strip()
    rows.append(this_line)
    height = height + 1
    if len(this_line) > width:
        width = len(this_line)


def get_x_y(x1, y1):
    y1 = y1 % height
    r = rows[y1]
    x1 = x1 % len(r)
    return r[x1]


product = 1
steps = ((1, 1), (3, 1), (5, 1), (7, 1), (1, 2))

for step in steps:
    x_step, y_step = step

    trees = 0
    x = 0
    for y in range(0, height, y_step):
        current = get_x_y(x, y)
        if current == "#":
            trees = trees + 1
        # print(current, end="")
        x = x + x_step

    # print("")
    print(f"{x_step} {y_step} Tree Count: {trees}")
    product = product * trees

print(f"Product: {product}")
