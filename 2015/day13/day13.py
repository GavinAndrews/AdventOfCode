import fileinput
import itertools
import re
from collections import defaultdict



def read_happiness(name):
    happiness = defaultdict(int)
    for line in fileinput.input(name):
        m = re.match(r"(\w+) would (gain|lose) (\d+) happiness units by sitting next to (\w+)\.", line)
        if m:
            happiness[m[1], m[4]] = int(m[3]) * (1 if m[2] == "gain" else -1)
    return happiness

# Part 1: the best total change in happiness for seating everyone at one
# round table.
#
# 1. A seat pair a-b is worth happiness[a, b] + happiness[b, a].
# 2. Rotating a round table changes nothing, so fix the first person and try
#    every order of the rest (7! = 5,040 for 8 people), wrapping round from
#    the last seat to the first.
#
# Part 2: add yourself, worth 0 to and from everyone.
#
# 3. The defaultdict gives 0 for any pair involving "me", so just add the
#    name to the list.


def table_score(happiness, table):
    return sum(happiness[a, b] + happiness[b, a] for a, b in zip(table, table[1:] + table[:1]))


def best(happiness, people):
    """The best score and a table that gets it."""
    first, *rest = people
    return max((table_score(happiness, (first, *order)), (first, *order))
               for order in itertools.permutations(rest))  # step 2


if __name__ == '__main__':
    example = read_happiness("test.txt")
    assert best(example, sorted({a for a, _ in example}))[0] == 330
    happiness = read_happiness("input.txt")
    people = sorted({a for a, _ in happiness})
    print("Part 1:", best(happiness, people)[0])
    print("Part 2:", best(happiness, people + ["me"])[0])  # step 3
