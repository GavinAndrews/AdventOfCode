---
algorithms: bit-manipulation, hash-map, parsing
puzzle: A program sets 36-bit masks and writes values to memory. Part 1 masks the values; part 2 masks the addresses, with floating bits writing to every combination; both sum the memory.
---

The program sets 36-bit masks and writes values to a sparse memory, kept as a dict.

- **Part 1:** a mask overwrites bits of the value. The solution turns it into an AND mask (1 wherever the mask is X or 1) and an OR mask (1 where it is 1), so each write is `value & and_mask | or_mask`.
- **Part 2:** the mask applies to the address instead. A 1 sets the bit, and each X floats, so the value is written to every address you get by setting the X bits to each combination: `2^k` addresses for `k` X bits. The solution counts `index` from 0 to `2^k - 1` and spreads its bits onto the X positions.

The answer to each part is the sum of the memory. Part 2 must not be run on the first example, whose 34 floating bits would mean billions of addresses.
