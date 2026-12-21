---
algorithms: recursive-descent, parsing, sorting
puzzle: Pairs of packets are nested lists, compared by set rules. Part 1 sums the indices of pairs already in order; part 2 sorts every packet with two dividers and multiplies their positions.
---

Packets are nested lists of integers, read by a small recursive-descent parser rather than `eval`. `order(a, b)` returns -1, 0 or 1 and recurses:

- two integers compare as numbers;
- two lists compare item by item, and the first item that decides wins; if one list runs out first, the shorter comes first;
- an integer against a list is first wrapped as `[n]`.

**Part 1:** adds the 1-based numbers of the pairs already in order.

**Part 2:** needs the dividers' positions once everything is sorted, but nothing is sorted. A divider's position is one plus the number of packets that order before it, and `[[6]]` also has `[[2]]` before it. So the answer is `(before([[2]]) + 1) × (before([[6]]) + 2)`.
