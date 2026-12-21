---
algorithms: bfs, state-space-search, hashing
puzzle: Generators and microchips for several elements are spread over four floors and must all reach the top, by an elevator that carries one or two items a floor at a time. A chip is fried if it shares a floor with another element's generator without its own; part 1 wants the fewest moves, and part 2 adds two more elements on the first floor.
---

Written in Kotlin: a breadth-first search over buildings. Each move takes the elevator up or down one floor with one or two items from its floor, and a building is kept only if no floor has a chip without its own generator alongside another element's generator.

The key to making it fast is in `simplify()`, which `equals` and `hashCode` use. It describes a building by the elevator's floor and, for each item, how far away its partner is, sorted, so which element is which doesn't matter. Two buildings that differ only by swapping element names count as one visited state, which cuts the search by a factor of up to n!.

- **Part 1:** 31 moves.
- **Part 2:** with elerium and dilithium chips and generators added to the first floor, 55 moves. With the pairs treated alike, the search meets only about 15,000 states.

There are no Kotlin tests for this day. `main` runs part 2, prints each solution as it finds it, and keeps going until the queue is empty. Leave out the extra elements in `buildScenario` for part 1. The example (11 moves) is now in `test.txt`. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the search in Python, with states as sorted (chip floor, generator floor) pairs, and checks the example and both answers.
