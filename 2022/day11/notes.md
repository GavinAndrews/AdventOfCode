---
algorithms: simulation, modular-arithmetic, parsing
puzzle: Monkeys pass items around, changing worry levels and choosing whom to throw to by divisibility tests. Part 1 multiplies the two busiest monkeys' inspection counts after 20 rounds with relief; part 2 after 10,000 rounds without it.
---

Each monkey is a class with its items, operation, divisibility test and targets.

- Part 1 runs 20 rounds, dividing worry by 3 after each inspection.
- Part 2 runs 10,000 rounds without dividing, so the worry levels would explode. But every test only asks "divisible by `d`?", so reduce every level modulo the product of all the divisors. That keeps every answer the same and the numbers small.
