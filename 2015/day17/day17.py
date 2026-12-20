import fileinput
import itertools



def read_containers(name):
    return [int(line) for line in fileinput.input(name) if line.strip()]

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

def fits_by_size(containers, litres):
    return {k: sum(sum(c) == litres for c in itertools.combinations(containers, k))
            for k in range(1, len(containers) + 1)}


def solve(containers, litres):
    fits = fits_by_size(containers, litres)
    return sum(fits.values()), fits[min(k for k, n in fits.items() if n)]  # step 2


if __name__ == '__main__':
    assert solve(read_containers("test.txt"), 25) == (4, 3)
    part1, part2 = solve(read_containers("input.txt"), 150)
    print("Part 1:", part1)
    print("Part 2:", part2)
