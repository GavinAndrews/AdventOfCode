import fileinput
import itertools
import math

weights = [int(line) for line in fileinput.input("input.txt") if line.strip()]

# Part 1: split the packages into 3 groups of equal weight; of the ways that
# give the first group the fewest packages, the smallest product of its
# weights (the "quantum entanglement").
#
# 1. Each group weighs total / 3. Try first groups by size, smallest first;
#    within the first size that has any, take the least product.
# 2. Strictly the other packages must also split evenly. Check that for the
#    winning group (and move on to the next-best if they can't).
#
# Part 2: four groups (the trunk), so each weighs total / 4.


def can_split(items, groups, target):
    """Can items be split into `groups` groups each weighing target?"""
    if groups == 1:
        return sum(items) == target
    for k in range(1, len(items) + 1):
        for combo in itertools.combinations(items, k):
            if sum(combo) == target:
                rest = list(items)
                for w in combo:
                    rest.remove(w)
                if can_split(rest, groups - 1, target):
                    return True
    return False


def best(groups):
    target = sum(weights) // groups
    for k in range(1, len(weights) + 1):  # step 1
        firsts = sorted((math.prod(c), c) for c in itertools.combinations(weights, k) if sum(c) == target)
        for qe, combo in firsts:
            rest = [w for w in weights if w not in combo]  # the weights are all different
            if can_split(rest, groups - 1, target):  # step 2
                return qe


assert len(set(weights)) == len(weights)
print("Part 1:", best(3))
print("Part 2:", best(4))
