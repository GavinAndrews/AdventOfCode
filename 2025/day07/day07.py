import fileinput

grid = [line.strip() for line in fileinput.input(files="input.txt") if line.strip()]

# Part 1: a beam starts at S and moves down. At a splitter (^) it stops, and
# new beams carry on down from the squares just left and right of it. Count
# how many times a beam is split.
#
# 1. Representation: beams only ever move straight down, so there is no need
#    to trace each beam as a path through the grid. Go down the grid one row
#    at a time and keep just the SET OF COLUMNS that have a beam in them.
#    Start with {column of S}.
# 2. For each row, build the next set: a beam column on '.' stays where it is;
#    a beam column on '^' is one split, and puts beams in c-1 and c+1
#    instead.
# 3. Being a set is what makes beams merge. In the example, two splitters
#    both send a beam into the gap between them, but the gap only gets one
#    beam ("a total of only three tachyon beams"), and that one beam is only
#    split once further down. A list would double count it.
# 4. A beam that leaves the side of the grid is dropped (c-1 or c+1 outside
#    0..width-1); in the example and input, splitters never sit on the edge,
#    so this does not actually happen, but it keeps the set honest.
# 5. The answer is the total number of splits: one for every (row, column)
#    where a beam meets a splitter.
width = len(grid[0])
beams = {grid[0].index("S")}  # step 1
splits = 0
for row in grid[1:]:
    next_beams = set()
    for c in beams:
        if row[c] == "^":  # step 2
            splits += 1  # step 5
            next_beams.update(x for x in (c - 1, c + 1) if 0 <= x < width)  # steps 3, 4
        else:
            next_beams.add(c)
    beams = next_beams

print("Part 1:", splits)

# Part 2: one particle takes BOTH ways at every splitter, each in its own
# timeline. Count the timelines at the end: that is, the number of distinct
# paths from S to the bottom of the grid.
#
# 1. Following every path one at a time is hopeless: each row of splitters
#    can double the count, and the input has 70 of them, so the number of
#    paths is astronomically large even though the grid is small.
# 2. Same row-by-row sweep as part 1, but where part 1 kept a SET of beam
#    columns, keep a COUNT per column: how many timelines have the particle
#    in that column at this row. Start with {column of S: 1}.
# 3. A column on '.' passes its count straight down. A column on '^' sends
#    its whole count both to c-1 and to c+1: every timeline that reaches the
#    splitter becomes two, one going each way.
# 4. Where part 1's set merged two beams into one, here the counts ADD: if 3
#    timelines arrive in a column from the left splitter and 2 from the
#    right one, 5 timelines are now there. They are still different
#    timelines (they took different routes), even though they are in the
#    same place. This is the same adding as Pascal's triangle.
# 5. At the bottom, every timeline is in exactly one column, so the answer
#    is the sum of the counts.
counts = {grid[0].index("S"): 1}  # step 2
for row in grid[1:]:
    next_counts = {}
    for c, n in counts.items():
        targets = (c - 1, c + 1) if row[c] == "^" else (c,)  # step 3
        for x in targets:
            if 0 <= x < width:
                next_counts[x] = next_counts.get(x, 0) + n  # step 4
    counts = next_counts

print("Part 2:", sum(counts.values()))  # step 5
