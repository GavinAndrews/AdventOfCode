import fileinput
from functools import cache

first, rest = "".join(fileinput.input("input.txt")).strip().split("\n\n")
towels = first.split(", ")
designs = rest.split()

# Part 1: how many designs can be made from the towel patterns?
#
# Part 2: the total number of different ways to make all the designs.
#
# 1. ways(design) = the number of ways to build the design from the start:
#    for each towel the design begins with, add the ways to build what's
#    left. An empty design has one way. Cache it: the same endings come up
#    again and again. Part 1 counts designs with at least one way.


@cache
def ways(design):
    if not design:
        return 1
    return sum(ways(design[len(t):]) for t in towels if design.startswith(t))


counts = [ways(d) for d in designs]
print("Part 1:", sum(n > 0 for n in counts))
print("Part 2:", sum(counts))
