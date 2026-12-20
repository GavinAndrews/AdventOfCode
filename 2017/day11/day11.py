import fileinput

# Part 1: how many steps away (on the hex grid) the child process ends up.
#
# 1. Use cube coordinates (x, y, z with x + y + z = 0): each of the six hex
#    directions changes two of them by +1 and -1.
# 2. The distance from the origin is then max(|x|, |y|, |z|).
#
# Part 2: the furthest it ever got. Track the distance after every step.

STEP = {"n": (0, 1, -1), "s": (0, -1, 1), "ne": (1, 0, -1), "sw": (-1, 0, 1), "nw": (-1, 1, 0), "se": (1, -1, 0)}

def read_moves(path):
    return "".join(fileinput.input(path)).strip().split(",")


def walk(moves, trace=None):
    x = y = z = furthest = 0
    for m in moves:
        dx, dy, dz = STEP[m]
        x, y, z = x + dx, y + dy, z + dz
        furthest = max(furthest, abs(x), abs(y), abs(z))  # step 2
        if trace is not None:
            trace(x, y, z)
    return max(abs(x), abs(y), abs(z)), furthest


if __name__ == '__main__':
    for name, steps in (("test.txt", 3), ("test2.txt", 0), ("test3.txt", 2), ("test4.txt", 3)):
        assert walk(read_moves(name))[0] == steps, name
    part1, part2 = walk(read_moves("input.txt"))
    print("Part 1:", part1)
    print("Part 2:", part2)
