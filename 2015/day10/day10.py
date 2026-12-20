import fileinput
import itertools

start = next(line.strip() for line in fileinput.input("input.txt") if line.strip())

# Part 1: apply look-and-say 40 times; how long is the result?
#
# 1. One round reads the digits as runs of equal digits and writes each run
#    as its length followed by the digit: 1211 -> one 1, one 2, two 1s ->
#    111221. itertools.groupby produces exactly those runs.
# 2. The length grows by about 30% a round (Conway's constant), so 50 rounds
#    reach a few million digits: still fine as a string.


def look_and_say(s):
    return "".join(f"{len(list(run))}{digit}" for digit, run in itertools.groupby(s))


s = start
for _ in range(40):
    s = look_and_say(s)
print("Part 1:", len(s))

# Part 2: the same, 50 times. Carry on 10 more rounds.

for _ in range(10):
    s = look_and_say(s)
print("Part 2:", len(s))
