import fileinput

moves = "".join(fileinput.input("input.txt")).strip().split(",")

# Part 1: how many steps away (on the hex grid) the child process ends up.
#
# 1. Use cube coordinates (x, y, z with x + y + z = 0): each of the six hex
#    directions changes two of them by +1 and -1.
# 2. The distance from the origin is then max(|x|, |y|, |z|).
#
# Part 2: the furthest it ever got. Track the distance after every step.

STEP = {"n": (0, 1, -1), "s": (0, -1, 1), "ne": (1, 0, -1), "sw": (-1, 0, 1), "nw": (-1, 1, 0), "se": (1, -1, 0)}

x = y = z = furthest = 0
for m in moves:
    dx, dy, dz = STEP[m]
    x, y, z = x + dx, y + dy, z + dz
    furthest = max(furthest, abs(x), abs(y), abs(z))  # step 2
print("Part 1:", max(abs(x), abs(y), abs(z)))
print("Part 2:", furthest)
