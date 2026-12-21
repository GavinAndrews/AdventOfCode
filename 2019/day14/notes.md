---
algorithms: topological-sort, simulation, binary-search
puzzle: Reactions turn fixed amounts of chemicals into batches of others, all starting from ORE. Part 1 wants the ORE for one FUEL; part 2 how much FUEL a trillion ORE can make.
---

Each reaction turns fixed amounts of some chemicals into a fixed batch of another, and everything comes from ORE.

- **Part 1:** keep a list of what is still required and a stock of leftovers. Take each requirement in turn, use up the leftovers first, run whole batches of its reaction (`ceil`), put the excess into stock and add the inputs to the list. ORE is just counted. The total is the ORE for one FUEL.
- **Part 2:** how much FUEL does a trillion ORE make? The ORE needed only grows with the FUEL, so binary search. A trillion divided by the cost of one FUEL is a lower bound, since the leftovers make the rest cheaper; doubling finds an upper bound. About 23 calls here.

Part 2 used to start counting at the answer itself, typed in by hand, and step up from it. It is now the binary search, `max_fuel()`. `read_file()` clears the module's recipe globals, so the solution can check all five puzzle examples (`test.txt` to `test5.txt`) before the input. The visualisation's build works out the amounts for one FUEL by going down the reactions in topological order, and checks them against the solution.
