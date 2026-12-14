import fileinput
from math import prod

# Spaces matter in this puzzle, so only remove the line ending, and pad every
# line to the same width so each column exists in every row.
rows = [line.rstrip("\r\n") for line in fileinput.input(files="input.txt")]
rows = [row for row in rows if row.strip()]
width = max(len(row) for row in rows)
rows = [row.ljust(width) for row in rows]
*number_rows, op_row = rows

OPS = {"+": sum, "*": prod}

# Part 1: the worksheet is a row of problems side by side. Each problem is a
# stack of numbers with + or * underneath; solve each and add the answers.
#
# 1. Problems are separated by a column that is blank in every row. So walk
#    the columns, and cut wherever a column is all spaces; each run of
#    non-blank columns between cuts is one problem.
# 2. Within a problem's columns, each number row holds one number. Its
#    left/right alignment does not matter, so strip the spaces and read it.
# 3. The operator sits somewhere in the bottom row of the problem's columns.
# 4. Apply it to all the numbers (sum or product) and add up the results.
#    Python ints do not overflow, so large products are fine.


def problems():
    """Yield (first column, end column) for each problem's block of columns."""
    start = None
    for c in range(width + 1):
        blank = c == width or all(row[c] == " " for row in rows)  # step 1
        if not blank and start is None:
            start = c
        elif blank and start is not None:
            yield start, c
            start = None


total = 0
for a, b in problems():
    numbers = [int(row[a:b]) for row in number_rows]  # step 2 (int ignores spaces)
    op = OPS[op_row[a:b].strip()]  # step 3
    total += op(numbers)  # step 4

print("Part 1:", total)

# Part 2: cephalopod math is read in columns. Each column of a problem is one
# number, most significant digit at the top; the problems are the same
# blocks of columns with the same operators.
#
# 1. This is why part 1 cut the worksheet by blank columns instead of
#    splitting on spaces: the column layout inside each block is now the
#    data. "123 / 45 / 6" in columns 0..2 reads down as 1, 24, 356.
# 2. For each column c of a block, join the characters of the number rows
#    from top to bottom, ignoring spaces, and read that as the number.
#    Short numbers are padded with spaces at the top or bottom depending on
#    their alignment; skipping the spaces gives the digits in order.
# 3. The puzzle reads right to left, but + and * do not care about order,
#    so the columns can be taken left to right.
# 4. The operator row is left out of step 2: the operator shares a column
#    with digits above it, so it must not be read as part of a number.

total = 0
for a, b in problems():
    numbers = [int("".join(row[c] for row in number_rows).replace(" ", "")) for c in range(a, b)]  # steps 2, 4
    total += OPS[op_row[a:b].strip()](numbers)  # step 3

print("Part 2:", total)
