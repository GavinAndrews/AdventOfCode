import fileinput
import itertools

# Part 1: apply look-and-say 40 times; how long is the result?
#
# 1. One round reads the digits as runs of equal digits and writes each run
#    as its length followed by the digit: 1211 -> one 1, one 2, two 1s ->
#    111221. itertools.groupby produces exactly those runs.
# 2. The length grows by about 30% a round (Conway's constant), so 50 rounds
#    reach a few million digits: still fine as a string.


def look_and_say(s):
    return "".join(f"{len(list(run))}{digit}" for digit, run in itertools.groupby(s))


def lengths(start, rounds):
    """The length after each round, 0 to rounds."""
    s, out = start, [len(start)]
    for _ in range(rounds):
        s = look_and_say(s)
        out.append(len(s))
    return out


# Part 2: the same, 50 times. Carry on 10 more rounds.

if __name__ == '__main__':
    s = "1"
    for want in ["11", "21", "1211", "111221", "312211"]:
        s = look_and_say(s)
        assert s == want
    start = next(line.strip() for line in fileinput.input("input.txt") if line.strip())
    n = lengths(start, 50)
    print("Part 1:", n[40])
    print("Part 2:", n[50])
