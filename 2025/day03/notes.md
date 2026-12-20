---
algorithms: greedy
---

To get the largest number from batteries kept in order, a bigger leading digit always wins. So pick the largest digit, leftmost copy, that still leaves enough batteries after it, then repeat on what is left.

Part 1 picks 2 digits and part 2 picks 12. It is the same sliding-window greedy pick, and it is one pass.
