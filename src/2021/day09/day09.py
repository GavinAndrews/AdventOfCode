import fileinput
import math

heights = {(r, c): int(ch)
           for r, line in enumerate(fileinput.input("input.txt"))
           for c, ch in enumerate(line.strip())}

# Part 1: the sum of the risk levels (height + 1) of the low points.
#
# 1. Keep the map as a dict from (row, column) to height. A missing key is
#    off the map, so neighbours() just filters on "in heights" and the edges
#    and corners need no special cases.
# 2. A low point is lower than every one of its (up to four) neighbours:
#    strictly lower, so two equal neighbouring heights are neither of them
#    a low point.
# 3. Add up height + 1 over the low points.


def neighbours(p):  # step 1
    r, c = p
    for q in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
        if q in heights:
            yield q


low_points = [p for p, h in heights.items()  # step 2
              if all(h < heights[q] for q in neighbours(p))]
print("Part 1:", sum(heights[p] + 1 for p in low_points))  # step 3

# Part 2: multiply together the sizes of the three largest basins.
#
# 4. The puzzle promises that the 9s are the walls: every other location
#    belongs to exactly one basin. So a basin is just a region of non-9
#    cells joined up/down/left/right, and each one holds one low point.
# 5. Flood-fill outwards from each low point, never stepping onto a 9, and
#    count the cells reached.
# 6. As a check of step 4, every non-9 cell must be in exactly one basin.
# 7. Multiply the three biggest sizes.


def basin(low):  # step 5
    seen, todo = {low}, [low]
    while todo:
        for q in neighbours(todo.pop()):
            if q not in seen and heights[q] != 9:
                seen.add(q)
                todo.append(q)
    return seen


basins = [basin(p) for p in low_points]
assert sum(map(len, basins)) == len(set().union(*basins)) == sum(h != 9 for h in heights.values())  # step 6
print("Part 2:", math.prod(sorted(map(len, basins))[-3:]))  # step 7
