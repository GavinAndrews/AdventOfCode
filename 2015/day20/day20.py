import fileinput

import numpy as np

target = int(next(line for line in fileinput.input("input.txt") if line.strip()))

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


def first_house(per_elf, limit=None):
    size = target // per_elf + 1  # step 2
    presents = np.zeros(size + 1, dtype=np.int64)
    for elf in range(1, size + 1):
        end = size + 1 if limit is None else min(size + 1, elf * limit + 1)
        presents[elf:end:elf] += per_elf * elf
    return int(np.argmax(presents >= target))


print("Part 1:", first_house(10))
print("Part 2:", first_house(11, limit=50))  # step 3
