import fileinput
import sys
from math import isqrt

lines = [line.strip() for line in fileinput.input("input.txt")]

params = dict(line.split(":", 1) for line in lines if line)
seed = params["Seed"].strip()
start = int(params["Password start"])
length = int(params["Password length"])


# Why not just build the string?
#
# Step N adds N letters, so after k steps the string is L + k(k+1)/2 long (L = len(seed)).
# That is fine for part 1, but part 2 asks about position ~10^14: that needs ~14 million
# steps and a string of 10^14 letters, far too big to hold in memory.
#
# Working backwards instead
#
# Letters never change once written, and every letter after the seed is a copy of an
# earlier letter. So to find the letter at position p we only need to know which earlier
# position it was copied from, and follow those copies back until we land in the seed.
#
# All positions are 1-based, as in the puzzle. Write L for len(seed).
#
# 1. Length before step N. Steps 1..N-1 have added 1 + 2 + ... + (N-1) letters, so
#        S(N) = L + N(N-1)/2
#    and step N writes positions S(N)+1 .. S(N)+N.
#
# 2. Which step wrote p? The step N with S(N) < p <= S(N) + N, i.e. the largest N with
#        N(N-1)/2 < p - L.
#    Write m = p - L. In integers N(N-1)/2 < m means N(N-1)/2 <= m-1, i.e.
#        N^2 - N - 2(m-1) <= 0  =>  N <= (1 + sqrt(1 + 8(m-1))) / 2
#    so N = (1 + isqrt(8(m-1) + 1)) // 2. isqrt is exact, so no floating-point errors even
#    at 10^14.
#
# 3. Where was it copied from? Step N reads positions N .. 2N-1 and appends them reversed.
#    The i-th new letter (i = p - S(N) - 1, counting from 0) is therefore the i-th letter
#    from the END of that block: position 2N-1-i.
#
#    (That block always exists by the time step N runs: 2N-1 <= L + N(N-1)/2 holds for
#    every N as long as the seed has at least 2 letters.)
#
# 4. Repeat with the new position until p <= L, then read it straight from the seed.
#
# Why this is fast: the source 2N-1-i is at most 2N-1, and N is about sqrt(2m), so each
# move takes p down to roughly 2*sqrt(2p). 10^14 -> ~3*10^7 -> ~1.5*10^4 -> ~350 -> ...
# reaches the seed in a handful of moves. Each move goes to a strictly smaller position,
# so the loop always ends.


def letter(p):
    """The letter at 1-based position p of the extended string, found without building it."""
    seed_length = len(seed)
    while p > seed_length:
        m = p - seed_length
        # The step that wrote p: the largest N with N(N-1)/2 < m (point 2 above).
        n = (1 + isqrt(8 * (m - 1) + 1)) // 2
        # How far into that step's new letters p is, counting from 0.
        i = p - (seed_length + n * (n - 1) // 2) - 1
        # Step n copied positions n .. 2n-1 reversed, so new letter i came from 2n-1-i.
        p = 2 * n - 1 - i
    return seed[p - 1]


def password(first):
    return "".join(letter(p) for p in range(first, first + length))


print("Part 1:", password(start))
# Part 2 is the same question 10^14 positions further on; working backwards handles it unchanged.
print("Part 2:", password(start + 100000000000000))
