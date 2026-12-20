import fileinput

# Part 1: the letters seen, in order, following the path.
#
# 1. Start at the | in the top row, heading down. Keep going straight; at a
#    + turn left or right, whichever way the path continues (the cell there
#    isn't a space). Letters sit on the path: collect them as we pass.
# 2. The path ends when the cell ahead is a space or off the map.
#
# Part 2: how many steps the packet takes (counting the starting cell).


def read_grid(path):
    return [line.rstrip("\n") for line in fileinput.input(path)]


def follow(grid, trace=None):
    def at(r, c):
        return grid[r][c] if 0 <= r < len(grid) and 0 <= c < len(grid[r]) else " "

    r, c, dr, dc = 0, grid[0].index("|"), 1, 0
    letters, steps = [], 0
    while at(r, c) != " ":  # step 2
        ch = at(r, c)
        steps += 1
        if trace is not None:
            trace(r, c)
        if ch.isalpha():
            letters.append(ch)
        elif ch == "+":  # step 1: turn towards the path
            dr, dc = next((tr, tc) for tr, tc in ((dc, dr), (-dc, -dr)) if at(r + tr, c + tc) != " ")
        r, c = r + dr, c + dc
    return "".join(letters), steps


if __name__ == '__main__':
    assert follow(read_grid("test.txt")) == ("ABCDEF", 38)
    letters, steps = follow(read_grid("input.txt"))
    print("Part 1:", letters)
    print("Part 2:", steps)
