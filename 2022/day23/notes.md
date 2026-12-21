---
algorithms: cellular-automaton, hash-map, sets
puzzle: Elves spread out on a grid, each proposing a move by rules that rotate each round. Part 1 counts the empty ground in their bounding box after 10 rounds; part 2 wants the first round in which no elf moves.
---

Each round:

1. An elf with no neighbours stays put.
2. The others propose a step in the first of N, S, W and E (rotating each round) whose three squares ahead are empty.
3. Elves move only where no other elf proposed the same square, which a `Counter` of the proposals shows.

Part 1 measures the empty ground after 10 rounds. Part 2 runs until no elf moves.
