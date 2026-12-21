---
algorithms: trees, networkx, topological-sort, recursion
puzzle: Programs stand on each other's discs to form a tower, each line giving a program, its weight and the programs it holds. Part 1 wants the bottom program; part 2 finds the one program whose weight unbalances the tower and what it should weigh.
---

The tower is a networkx `DiGraph` with edges from each program to those standing on it.

- **Part 1:** the bottom program is the one node with no incoming edge: `cyrupz`.
- **Part 2:** walk the nodes in reverse topological order (children before parents), so each program's total is its own weight plus its children's totals. Then, still deepest first, find a program whose children's totals disagree. The odd child out (the total that appears once) is wrong by the difference from the others. In the input the search follows a chain of four levels out from the bottom, up to `cwwwj`: it weighs 201, but should weigh 193.

Deepest first matters: one wrong weight unbalances every program below it, all the way down to the bottom.

The solution used to run at module level. It now has `read_tower`, `part1`, `totals` and `part2` functions, and the main checks the puzzle's example (`test.txt`: `tknk`, and `ugml` should weigh 60) first.
