import fileinput
import itertools

containers = [int(line) for line in fileinput.input("input.txt") if line.strip()]
EGGNOG = 150

# Part 1: how many combinations of containers hold exactly 150 litres?
#
# 1. Containers of the same size still count as different containers, so
#    choose by position: 20 containers means 2^20 (about a million) subsets,
#    which itertools.combinations walks quickly, size by size.
#
# Part 2: how many of those combinations use the fewest containers?
#
# 2. Count the fitting combinations per size; the answer is the count for
#    the smallest size that has any.

fits = {k: sum(sum(c) == EGGNOG for c in itertools.combinations(containers, k))
        for k in range(1, len(containers) + 1)}
print("Part 1:", sum(fits.values()))
print("Part 2:", fits[min(k for k, n in fits.items() if n)])  # step 2
