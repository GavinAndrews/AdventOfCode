import fileinput
import re

FIRST, FACTOR, MOD = 20151125, 252533, 33554393


# Part 1 (the only part): the code at (row, column) of the manual's grid.
#
# 1. The grid is filled along diagonals: diagonal d (where row + column =
#    d + 1) holds d codes, starting at the bottom-left. So (row, column) is
#    code number (d - 1) d / 2 + column, with d = row + column - 1.
# 2. Each code is the previous one times 252533, mod 33554393, so the n-th
#    code is 20151125 * 252533^(n - 1) mod 33554393: Python's three-argument
#    pow does that power quickly, by repeated squaring.

def read_target(name):
    row, column = map(int, re.findall(r"\d+", "".join(fileinput.input(name))))
    return row, column


def index_of(row, column):
    d = row + column - 1
    return (d - 1) * d // 2 + column  # step 1


def code_at(row, column):
    return FIRST * pow(FACTOR, index_of(row, column) - 1, MOD) % MOD  # step 2


def read_table(name):
    # The puzzle's corner of the grid: a header line, a rule, then "r | codes..." rows.
    rows = [l for l in open(name) if "|" in l and l.split("|")[0].strip().isdigit()]
    return {(int(l.split("|")[0]), c + 1): int(v) for l in rows for c, v in enumerate(l.split("|")[1].split())}


if __name__ == '__main__':
    assert index_of(4, 2) == 12 and index_of(1, 5) == 15
    table = read_table("test.txt")
    assert len(table) == 36 and all(code_at(r, c) == v for (r, c), v in table.items())
    print("Part 1:", code_at(*read_target("input.txt")))
