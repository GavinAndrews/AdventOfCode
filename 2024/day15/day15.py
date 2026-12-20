import fileinput

warehouse, moves = "".join(fileinput.input("input.txt")).split("\n\n")
moves = moves.replace("\n", "")
STEP = {"^": (-1, 0), "v": (1, 0), "<": (0, -1), ">": (0, 1)}

# Part 1: the sum of the boxes' GPS coordinates (100 x row + column) after
# the robot makes all its moves.
#
# 1. A move pushes everything in a line in front of the robot. Collect the
#    cells that would move: starting from the robot, keep adding the cell
#    ahead of each cell already collected while it holds a box. If any of
#    them runs into a wall, nothing moves; otherwise everything collected
#    shifts one step.
#
# Part 2: the same in a warehouse twice as wide, where boxes are two cells
# ([ and ]).
#
# 2. The same collecting works if, whenever we add half a box, we add the
#    other half too: a wide box pushed up or down can then push two boxes
#    above it, and so on, which the search gathers like a flood fill.


def run(lines):
    grid = {(r, c): ch for r, line in enumerate(lines) for c, ch in enumerate(line)}
    robot = next(p for p, ch in grid.items() if ch == "@")
    for m in moves:
        dr, dc = STEP[m]
        todo, moving, blocked = [robot], [], False
        while todo:  # step 1
            p = todo.pop()
            if p in moving:
                continue
            moving.append(p)
            q = (p[0] + dr, p[1] + dc)
            ahead = grid[q]
            if ahead == "#":
                blocked = True
                break
            if ahead in "O[]":
                todo.append(q)
                if ahead == "[":  # step 2: bring the other half
                    todo.append((q[0], q[1] + 1))
                elif ahead == "]":
                    todo.append((q[0], q[1] - 1))
        if blocked:
            continue
        old = {p: grid[p] for p in moving}
        for p in moving:
            grid[p] = "."
        for (r, c), ch in old.items():
            grid[r + dr, c + dc] = ch
        robot = (robot[0] + dr, robot[1] + dc)
    return sum(100 * r + c for (r, c), ch in grid.items() if ch in "O[")


lines = warehouse.split("\n")
print("Part 1:", run(lines))
WIDE = {"#": "##", "O": "[]", ".": "..", "@": "@."}
print("Part 2:", run(["".join(WIDE[ch] for ch in line) for line in lines]))
