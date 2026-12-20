import fileinput
import itertools
import math


def read_weights(name):
    return [int(line) for line in fileinput.input(name) if line.strip()]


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


def split(items, groups, target):
    """A way to split items into `groups` groups each weighing target, or None."""
    if groups == 1:
        return [list(items)] if sum(items) == target else None
    for k in range(1, len(items) + 1):
        for combo in itertools.combinations(items, k):
            if sum(combo) == target:
                rest = list(items)
                for w in combo:
                    rest.remove(w)
                others = split(rest, groups - 1, target)
                if others:
                    return [list(combo)] + others
    return None


def best(weights, groups, trace=None):
    """The least quantum entanglement, and the whole split that gives it."""
    target = sum(weights) // groups
    for k in range(1, len(weights) + 1):  # step 1
        firsts = sorted((math.prod(c), c) for c in itertools.combinations(weights, k) if sum(c) == target)
        if trace is not None:
            trace.append([k, len(firsts)])
        for qe, combo in firsts:
            rest = [w for w in weights if w not in combo]  # the weights are all different
            others = split(rest, groups - 1, target)  # step 2
            if others:
                return qe, [list(combo)] + others


if __name__ == '__main__':
    example = read_weights("test.txt")
    assert best(example, 3)[0] == 99 and best(example, 4)[0] == 44
    weights = read_weights("input.txt")
    assert len(set(weights)) == len(weights)
    print("Part 1:", best(weights, 3)[0])
    print("Part 2:", best(weights, 4)[0])
