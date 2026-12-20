import fileinput
from functools import cmp_to_key

rule_block, update_block = "".join(fileinput.input("input.txt")).strip().split("\n\n")
before = {tuple(map(int, line.split("|"))) for line in rule_block.splitlines()}
updates = [list(map(int, line.split(","))) for line in update_block.splitlines()]

# Part 1: the sum of the middle page numbers of the updates already in the
# right order.
#
# 1. Each rule X|Y says X must come before Y when both are in an update.
#    The input has a rule for every pair of pages that share an update, so
#    the rules work as a comparison: sort each update with it.
# 2. An update is in order if sorting leaves it unchanged.
#
# Part 2: the sum of the middle pages of the others, once sorted.


def order(a, b):  # step 1
    return -1 if (a, b) in before else 1 if (b, a) in before else 0


right = wrong = 0
for pages in updates:
    fixed = sorted(pages, key=cmp_to_key(order))
    middle = fixed[len(fixed) // 2]
    if fixed == pages:  # step 2
        right += middle
    else:
        wrong += middle
assert all((a, b) in before or (b, a) in before for p in updates for i, a in enumerate(p) for b in p[i + 1:])
print("Part 1:", right)
print("Part 2:", wrong)
