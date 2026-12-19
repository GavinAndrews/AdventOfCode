import fileinput
import itertools

start = {(r, c): int(ch)
         for r, line in enumerate(fileinput.input("input.txt"))
         for c, ch in enumerate(line.strip())}

# Part 1: the total number of flashes in the first 100 steps.
#
# 1. Keep the energy levels in a dict from (row, column) to level, so the
#    neighbours of a cell are the up-to-8 positions around it that are keys.
# 2. A step: add 1 to everyone. Everyone now above 9 is due to flash; put
#    them on a to-do list.
# 3. Take an octopus off the list and flash it: add 1 to each neighbour. A
#    neighbour that this pushes from 9 to 10 joins the list. Checking for
#    "exactly 10" (not "above 9") means each octopus is queued once at
#    most, which is the "flashes at most once per step" rule.
# 4. When the list is empty, every octopus above 9 flashed: set them to 0.
# 5. Run 100 steps and add up the flashes.


def neighbours(p):  # step 1
    r, c = p
    for dr, dc in itertools.product((-1, 0, 1), repeat=2):
        q = (r + dr, c + dc)
        if q != p and q in start:
            yield q


def step(energy):
    """Run one step on energy (changed in place); return the octopuses that flashed, in order."""
    for p in energy:  # step 2
        energy[p] += 1
    todo = [p for p in energy if energy[p] > 9]
    flashed = []
    while todo:  # step 3
        p = todo.pop()
        flashed.append(p)
        for q in neighbours(p):
            energy[q] += 1
            if energy[q] == 10:
                todo.append(q)
    for p in flashed:  # step 4
        energy[p] = 0
    return flashed


energy = dict(start)
print("Part 1:", sum(len(step(energy)) for _ in range(100)))  # step 5

# Part 2: the first step on which every octopus flashes.
#
# 6. Carry on from a fresh copy of the start and stop at the first step
#    whose flashes cover the whole grid. (After a step like that, every
#    octopus is at 0 together, so from then on they stay in sync.)

energy = dict(start)
first_sync = next(n for n in itertools.count(1) if len(step(energy)) == len(energy))
print("Part 2:", first_sync)
