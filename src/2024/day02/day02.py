import fileinput

reports = [list(map(int, line.split())) for line in fileinput.input("input.txt") if line.strip()]

# Part 1: how many reports are safe?
#
# 1. Safe means the levels all go up or all go down, each step by 1 to 3.
#
# Part 2: a report also counts as safe if removing any one level makes it
# safe (the Problem Dampener). Try each removal: reports are short.


def safe(levels):  # step 1
    steps = [b - a for a, b in zip(levels, levels[1:])]
    return all(1 <= s <= 3 for s in steps) or all(-3 <= s <= -1 for s in steps)


print("Part 1:", sum(map(safe, reports)))
print("Part 2:", sum(any(safe(r[:i] + r[i + 1:]) for i in range(len(r))) for r in reports))
