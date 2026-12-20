import fileinput
import re

sues = {}
for line in fileinput.input("input.txt"):
    m = re.match(r"Sue (\d+): (.*)", line.strip())
    if m:
        sues[int(m[1])] = {k: int(v) for k, v in re.findall(r"(\w+): (\d+)", m[2])}

# What the MFCSAM read off the gift wrapping.
TICKER = {"children": 3, "cats": 7, "samoyeds": 2, "pomeranians": 3, "akitas": 0,
          "vizslas": 0, "goldfish": 5, "trees": 3, "cars": 2, "perfumes": 1}

# Part 1: which Aunt Sue sent the gift?
#
# 1. Each Sue lists only 3 of the 10 things; the rest are unknown, so a Sue
#    matches if every thing she does list equals the ticker's reading.
#
# Part 2: the ticker's cats and trees readings are really "more than", and
# pomeranians and goldfish "fewer than".
#
# 2. Same match, with those four compared by > or < instead of ==.
# 3. Both parts should leave exactly one Sue; the asserts check that.

COMPARE = {"cats": int.__gt__, "trees": int.__gt__, "pomeranians": int.__lt__, "goldfish": int.__lt__}


def matches(things, ranges=False):
    return all((COMPARE.get(k, int.__eq__) if ranges else int.__eq__)(v, TICKER[k]) for k, v in things.items())


for ranges in (False, True):
    found = [n for n, things in sues.items() if matches(things, ranges)]
    assert len(found) == 1, found  # step 3
    print(f"Part {1 + ranges}:", found[0])
