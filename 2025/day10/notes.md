---
algorithms: bit-manipulation, brute-force, linear-algebra, memoisation
---

Part 1: pressing a button twice undoes it, so each button is pressed 0 or 1 times. Lights are bits and buttons are XOR masks. Try sets of buttons in increasing size until one matches.

Part 2 needs counters to reach exact joltages, with presses counted. Two methods, which agree:

1. Parity halving. Any solution is `x = p + 2y`, where `p`, the 0/1 presses, fixes the parity of each counter. Try every parity pattern `p` that matches, halve the remainder, and recurse with memoisation.
2. Gaussian elimination. Reduce the button matrix to row echelon form and search the few free buttons. The rest follow.

The second method was added as an independent check.
