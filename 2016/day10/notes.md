---
algorithms: simulation, parsing, topological-sort
puzzle: Bots pass numbered chips around: a bot holding two gives the lower and the higher to the targets its rule names, other bots or output bins. Part 1 wants the bot that compares chips 61 and 17; part 2 multiplies the chips that end up in outputs 0, 1 and 2.
---

Written in Kotlin. Each bot is an object with a low rule and a high rule, each pointing at another bot or at an output bin. When a bot holds two chips and has both rules, it fires: the lower chip goes one way and the higher the other. Rules can arrive after the chips, so after reading everything the solution sweeps the bots until nothing changes.

- **Part 1:** the bot that compares 61 with 17 prints itself: bot 73.
- **Part 2:** outputs 0, 1 and 2 end with 5, 13 and 61, and the product is 3,965.

There are no Kotlin tests for this day. `main` reads the input by its old `main/aoc2016/...` path, and prints both answers along the way. The example (bot 2, product 30) is in `test.txt`. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the simulation in Python with a queue of bots holding two chips, and checks the example and both answers.

The page lays the bots out by generation: a bot's generation is one more than the latest one that handed it a chip. The 210 bots form a neat diamond 39 generations long.
