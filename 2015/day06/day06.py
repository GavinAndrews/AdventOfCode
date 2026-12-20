import fileinput
import re



def parse(lines):
    steps = []
    for line in lines:
        m = re.match(r"(turn on|turn off|toggle) (\d+),(\d+) through (\d+),(\d+)", line)
        if m:
            steps.append((m[1], *map(int, m.groups()[1:])))
    return steps

# Part 1: how many of the 1000 x 1000 lights are lit after the instructions.
#
# 1. Hold each row of lights as one Python int used as a bit set (bit x is
#    light x). A rectangle's columns x1..x2 are then a single mask, and
#    "turn on", "turn off" and "toggle" are |=, &= ~ and ^= on each of its
#    rows: no loop over individual lights.
# 2. Count the lit lights by counting the set bits of every row.

def lit(steps):
    rows = [0] * 1000
    for action, x1, y1, x2, y2 in steps:
        mask = ((1 << (x2 - x1 + 1)) - 1) << x1  # step 1
        for y in range(y1, y2 + 1):
            if action == "turn on":
                rows[y] |= mask
            elif action == "turn off":
                rows[y] &= ~mask
            else:
                rows[y] ^= mask
    return rows


def part1(steps):
    return sum(row.bit_count() for row in lit(steps))  # step 2

# Part 2: the lights have brightness instead: on adds 1, off takes 1 away
# (never below 0), toggle adds 2. What is the total brightness?
#
# 3. Bits can't hold a brightness, so keep a list of numbers per row and
#    rewrite the rectangle's slice of each row with a list comprehension.
#    (numpy would do each rectangle in one step, but plain lists are quick
#    enough here: a few seconds.)

CHANGE = {"turn on": 1, "turn off": -1, "toggle": 2}


def brightness(steps):
    grid = [[0] * 1000 for _ in range(1000)]
    for action, x1, y1, x2, y2 in steps:
        change = CHANGE[action]
        for y in range(y1, y2 + 1):
            row = grid[y]
            row[x1:x2 + 1] = [max(0, v + change) for v in row[x1:x2 + 1]]  # step 3
    return grid


def part2(steps):
    return sum(map(sum, brightness(steps)))


if __name__ == '__main__':
    assert part1(parse(["turn on 0,0 through 999,999"])) == 1_000_000
    assert part1(parse(["turn on 0,0 through 999,999", "toggle 0,0 through 999,0"])) == 999_000
    assert part1(parse(["turn on 0,0 through 999,999", "turn off 499,499 through 500,500"])) == 999_996
    assert part2(parse(["turn on 0,0 through 0,0"])) == 1 and part2(parse(["toggle 0,0 through 999,999"])) == 2_000_000
    steps = parse(fileinput.input("input.txt"))
    print("Part 1:", part1(steps))
    print("Part 2:", part2(steps))
