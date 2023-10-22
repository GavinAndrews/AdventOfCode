import fileinput

import numpy as np

lines = list(map(lambda s: s.strip(), fileinput.input(files="input.txt")))

height = len(lines)
width = len(lines[0])

trees = np.zeros((width, height))

for y, l in enumerate(lines):
    for x, c in enumerate(l):
        trees[x, y] = int(c)


def print_array(a):
    for y in range(0, height):
        for x in range(0, width):
            v = int(a[x, y])
            if v == -1:
                v = "x"
            print(v, end="")
        print()


def part_1():
    global y, z, x, n

    from_left = np.zeros((width, height))
    from_right = np.zeros((width, height))
    from_top = np.zeros((width, height))
    from_bottom = np.zeros((width, height))

    for y in range(0, height):
        z = -1
        for x in range(0, width):
            from_left[x, y] = z
            z = max(z, trees[x, y])

    for y in range(0, height):
        z = -1
        for x in range(width - 1, -1, -1):
            from_right[x, y] = z
            z = max(z, trees[x, y])
    for x in range(0, width):
        z = -1
        for y in range(0, height):
            from_top[x, y] = z
            z = max(z, trees[x, y])
    for x in range(0, width):
        z = -1
        for y in range(height - 1, -1, -1):
            from_bottom[x, y] = z
            z = max(z, trees[x, y])

    n = 0
    for y in range(0, height):
        for x in range(0, width):
            z = trees[x, y]
            if z > from_left[x, y] or z > from_right[x, y] or z > from_top[x, y] or z > from_bottom[x, y]:
                n = n + 1

    print(f"Hidden Trees: {n}")
    return n


def part_2():
    global y, x, z
    max_scenic_score = None
    for y in range(0, height):
        for x in range(0, width):

            z = trees[x, y]
            # Look Left
            x1 = x - 1
            n1 = 0
            while x1 >= 0:
                z1 = trees[x1, y]
                n1 = n1 + 1
                if z1 >= z:
                    break
                x1 = x1 - 1

            # Look Right
            x1 = x + 1
            n2 = 0
            while x1 < width:
                z1 = trees[x1, y]
                n2 = n2 + 1
                if z1 >= z:
                    break
                x1 = x1 + 1

            # Look Up
            y1 = y - 1
            n3 = 0
            while y1 >= 0:
                z1 = trees[x, y1]
                n3 = n3 + 1
                if z1 >= z:
                    break
                y1 = y1 - 1

            # Look Down
            y1 = y + 1
            n4 = 0
            while y1 < height:
                z1 = trees[x, y1]
                n4 = n4 + 1
                if z1 >= z:
                    break
                y1 = y1 + 1

            scenic_score = n1 * n2 * n3 * n4

            max_scenic_score = scenic_score if max_scenic_score is None else max(max_scenic_score, scenic_score)

    print(f"Best Scenic Score: {max_scenic_score}")
    return max_scenic_score


assert part_1() == 1809
assert part_2() == 479400
