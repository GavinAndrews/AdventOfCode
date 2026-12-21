---
algorithms: recursive-descent, bit-manipulation, parsing
puzzle: A transmission in hex holds nested packets: literals and operators. Part 1 sums the version numbers of every packet; part 2 evaluates the expression the packets describe.
---

Expand the hex into bits and parse packets recursively.

- Every packet starts with a version and a type.
- Type 4 is a literal, read in 5-bit groups.
- Any other type is an operator, whose sub-packets are given by a total length in bits or by a count.

Part 1 adds the versions. Part 2 evaluates the tree: sum, product, min, max, and the comparisons.
