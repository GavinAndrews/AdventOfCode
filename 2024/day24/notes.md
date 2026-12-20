---
algorithms: reverse-engineering, recursive-descent, permutations
---

Part 1 evaluates each wire recursively from its gate.

Part 2: the circuit should be a ripple-carry adder, and in one every gate fits a pattern:

- a `z` output comes from an XOR (except the last `z`, which comes from an OR);
- an XOR that doesn't read `x` and `y` directly must output a `z`;
- an AND (beyond bit 0) must feed an OR.

The outputs that break those rules are the 8 swapped wires. To confirm, try every way of pairing them (105) and test one on random additions.
