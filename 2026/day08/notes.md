---
algorithms: closed-form, number-theory
puzzle: A string grows by copying ever longer reversed stretches of itself onto its end, from a seed. Part 1 reads a password from given positions; part 2 reads one so far along that the string cannot be written out.
---

Every step appends a reversed copy of an earlier stretch of the string. Part 2 asks about position about 10^14, so the string can't be built. Instead, trace a position back to the letter it was copied from.

1. Before step N, the string has `L + N(N-1)/2` letters.
2. The step that wrote position `p` comes straight from `isqrt`. It is exact, so there is no floating-point error at 10^14.
3. Step N copies positions `N .. 2N-1` in reverse, so the `i`-th new letter came from position `2N-1-i`.

Each move takes `p` down to about `2*sqrt(2p)`, so only a handful are needed to land in the seed.
