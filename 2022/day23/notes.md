---
algorithms: cellular-automaton, hash-map, sets
---

Each round:

1. An elf with no neighbours stays put.
2. The others propose a step in the first of N, S, W and E (rotating each round) whose three squares ahead are empty.
3. Elves move only where no other elf proposed the same square, which a `Counter` of the proposals shows.

Part 1 measures the empty ground after 10 rounds. Part 2 runs until no elf moves.
