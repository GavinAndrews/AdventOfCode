---
algorithms: greedy
puzzle: Banks of batteries are rows of digits, and turning some on, in order, makes a joltage. Part 1 sums each bank's largest two-battery joltage; part 2 its largest twelve-battery one.
---

To get the largest number from batteries kept in order, a bigger leading digit always wins. So pick the largest digit, leftmost copy, that still leaves enough batteries after it, then repeat on what is left.

Part 1 picks 2 digits and part 2 picks 12. It is the same sliding-window greedy pick, and it is one pass.
