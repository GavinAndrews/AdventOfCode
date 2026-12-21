---
algorithms: sets, hash-map, parsing
puzzle: Groups of people list the questions they answered yes to. Part 1 sums, per group, the questions anyone answered; part 2 those everyone answered.
---

The groups are separated by blank lines, and each person's answers sit on one line.

- **Part 1:** counts, per group, the questions anyone answered yes to: the union of the people's sets.
- **Part 2:** counts the questions everyone answered: the intersection.

The first solution is a generator that yields each group. It counts each letter in a dictionary, and a letter whose count equals the group's size was answered by everyone. Below it, marked "Another Solution", is the same in three lines of `map`, `partial` and `reduce(set.union, ...)` / `reduce(set.intersection, ...)`.

`test.txt` is a single group of four people who all answered `a`. The puzzle's own five-group example is now in `test2.txt`.
