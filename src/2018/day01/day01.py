import fileinput
import itertools

changes = [int(line) for line in fileinput.input("input.txt") if line.strip()]

# Part 1: the frequency after all the changes: their sum.
#
# Part 2: the first frequency reached twice, going round the list of
# changes as many times as needed.
#
# 1. Keep a running total over itertools.cycle(changes) and a set of the
#    frequencies seen (starting with 0); stop at the first repeat.

print("Part 1:", sum(changes))

seen, freq = {0}, 0
for change in itertools.cycle(changes):
    freq += change
    if freq in seen:
        break
    seen.add(freq)
print("Part 2:", freq)
