---
algorithms: closed-form, recursion
puzzle: Each module's fuel is its mass divided by three, rounded down, minus two. Part 1 adds that up over all the modules; part 2 also counts the fuel needed for the fuel, and so on.
---

Each module's fuel is its mass divided by three, rounded down, minus two.

- **Part 1:** add that up over the hundred modules.
- **Part 2:** the fuel has mass too, so it needs fuel, which needs fuel of its own. `calculateFuelPart2` recurses until the formula gives zero or less, and adds up the chain. Each step is about a third of the one before, so the total is close to 1 + ⅓ + ⅑ + … = 1½ times part 1. Here it is 1.499 times.

The main now checks the puzzle's example masses (also in `test.txt`) before the input. The page draws each module's chain as one stacked bar: the first step blue, the fuel for the fuel in green. Click a bar to see its chain worked out.
