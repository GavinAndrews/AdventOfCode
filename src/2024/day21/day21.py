import fileinput
from functools import cache

codes = [line.strip() for line in fileinput.input("input.txt") if line.strip()]

NUMERIC = {ch: (r, c) for r, row in enumerate(["789", "456", "123", " 0A"]) for c, ch in enumerate(row)}
ARROWS = {ch: (r, c) for r, row in enumerate([" ^A", "<v>"]) for c, ch in enumerate(row)}

# Part 1: a chain of keypads. You type on an arrow keypad that steers a robot
# at an arrow keypad, that steers a robot at another arrow keypad, that
# steers the robot at the door's numeric keypad. Each robot arm starts on A.
# Find the fewest presses for each code; add up presses x the code's number.
#
# 1. To press key b after key a on some keypad, the robot one level up has
#    to tap out the moves from a to b and then A. Going straight, the moves
#    are some ups/downs and some lefts/rights; mixing them up only adds
#    presses above (switching direction costs a trip on the keypad above),
#    so only two orders are worth trying: all horizontal moves first, or all
#    vertical first.
# 2. Neither order may pass over the keypad's gap; if one does, only the
#    other is allowed.
# 3. cost(a, b, depth) = the fewest presses of YOUR keypad that make the
#    robot `depth` levels down press b, starting with its arm on a. At
#    depth 0 that is you pressing b directly: 1. Otherwise it is the cheaper
#    order from step 1, where each move sequence (ending in A) is typed one
#    level up, starting from A: the sum of cost(x, y, depth - 1) over its
#    consecutive keys.
# 4. Every level's arm is back on A after each press it makes, which is why
#    the levels can be costed independently and the costs cached.
#
# Part 2: 25 robots with arrow keypads instead of 2. The cache makes this
# the same amount of work per level.


def orders(pad, a, b):
    """The move strings (each ending in A) worth trying to go from a to b on pad."""
    (r1, c1), (r2, c2) = pad[a], pad[b]
    vert = ("v" if r2 > r1 else "^") * abs(r2 - r1)
    horiz = (">" if c2 > c1 else "<") * abs(c2 - c1)
    gap = pad[" "]
    out = []
    if (r1, c2) != gap:  # horizontal first passes through the corner (r1, c2)
        out.append(horiz + vert + "A")
    if (r2, c1) != gap:  # vertical first passes through (r2, c1)
        out.append(vert + horiz + "A")
    return out


@cache
def cost(a, b, depth, numeric=False):
    if depth == 0:
        return 1
    pad = NUMERIC if numeric else ARROWS
    return min(sum(cost(x, y, depth - 1) for x, y in zip("A" + moves, moves)) for moves in orders(pad, a, b))


def presses(code, robots):
    # the numeric keypad is driven through `robots` arrow keypads, plus yours
    return sum(cost(a, b, robots + 1, numeric=True) for a, b in zip("A" + code, code))


print("Part 1:", sum(presses(code, 2) * int(code[:-1]) for code in codes))
print("Part 2:", sum(presses(code, 25) * int(code[:-1]) for code in codes))
