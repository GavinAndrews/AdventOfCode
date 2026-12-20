import fileinput
import re

import numpy as np

start_a, start_b = map(int, re.findall(r"\d+", "".join(fileinput.input("input.txt"))))
MOD = 2147483647
FACTOR_A, FACTOR_B = 16807, 48271

# Part 1: of the first 40 million pairs, how many agree in their lowest 16
# bits?
#
# 1. Each generator is value = value * factor mod 2147483647. A Python loop
#    of 80 million steps is slow, so make values a million at a time with
#    numpy: if P[j] = factor^j mod M, the next chunk is (last * factor) * P
#    mod M. Every number is below 2^31, so the products fit in int64.
#
# Part 2: A only hands over multiples of 4 and B multiples of 8; compare the
# first 5 million values each hands over.
#
# 2. Generate each stream in chunks, keep the values that pass the filter,
#    and stop once there are enough.

CHUNK = 1 << 20


def stream(start, factor, count, multiple=1):
    """The first `count` values of a generator that pass `value % multiple == 0`."""
    powers = np.empty(CHUNK, dtype=np.int64)  # step 1: factor^1 .. factor^CHUNK
    powers[0] = factor
    for j in range(1, CHUNK):
        powers[j] = powers[j - 1] * factor % MOD
    out, have, last = [], 0, start
    while have < count:
        chunk = last * powers % MOD
        last = int(chunk[-1])
        kept = chunk[chunk % multiple == 0]
        out.append(kept)
        have += len(kept)
    return np.concatenate(out)[:count]


def judge(a, b):
    return int(np.count_nonzero((a & 0xFFFF) == (b & 0xFFFF)))


N1, N2 = 40_000_000, 5_000_000
print("Part 1:", judge(stream(start_a, FACTOR_A, N1), stream(start_b, FACTOR_B, N1)))
print("Part 2:", judge(stream(start_a, FACTOR_A, N2, 4), stream(start_b, FACTOR_B, N2, 8)))  # step 2
