---
algorithms: permutations, travelling-salesman, brute-force
puzzle: A group of guests sits around one round table, and each person gains or loses happiness depending on who sits beside them. Part 1 asks for the best total change in happiness; part 2 adds you to the table, indifferent to everyone.
---

Written in Python. A round-table version of the travelling salesman problem, small enough to try every order.

1. A pair of neighbours a, b is worth happiness[a, b] + happiness[b, a].
2. Turning a round table changes nothing, so fix the first person and try every order of the other 7: 5,040 tables, wrapping round from the last seat to the first.
3. For part 2, add "me": the `defaultdict` gives 0 for every pair that includes me, so nothing else changes.

- **Part 1:** the best seating changes happiness by 618.
- **Part 2:** with me at the table, 601. I break one pair, and the best order puts me between Bob and Eric, whose pair was the least worth keeping (+17).

The puzzle's four-person example (330) is now in `test.txt`, and `day13.py` checks it.
