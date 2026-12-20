import fileinput

import numpy as np



def read_target(name):
    return int(next(line for line in fileinput.input(name) if line.strip()))

# Part 1: the lowest house number that gets at least the target presents.
#
# 1. Elf n visits houses n, 2n, 3n, ... and leaves 10n presents, so house h
#    gets 10 times the sum of h's divisors.
# 2. Sum of divisors >= target / 10 happens before house target / 10 (house
#    h itself gets at least 10h from elf h), so a sieve over that range finds
#    it: every elf adds its presents to every multiple, with numpy slices.
#
# Part 2: each elf now stops after 50 houses and leaves 11n presents.
#
# 3. Same sieve, but elf n only reaches n, 2n, ..., 50n.


def presents_upto(size, per_elf, limit=None):
    """The presents each house 0..size gets."""
    presents = np.zeros(size + 1, dtype=np.int64)
    for elf in range(1, size + 1):
        end = size + 1 if limit is None else min(size + 1, elf * limit + 1)
        presents[elf:end:elf] += per_elf * elf
    return presents


def first_house(target, per_elf, limit=None):
    presents = presents_upto(target // per_elf + 1, per_elf, limit)  # step 2
    return int(np.argmax(presents >= target))


if __name__ == '__main__':
    # The puzzle's example: the presents at houses 1 to 9.
    assert list(presents_upto(9, 10)[1:]) == [10, 30, 40, 70, 60, 120, 80, 150, 130]
    target = read_target("input.txt")
    print("Part 1:", first_house(target, 10))
    print("Part 2:", first_house(target, 11, limit=50))  # step 3
