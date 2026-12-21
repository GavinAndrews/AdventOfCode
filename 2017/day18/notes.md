---
algorithms: virtual-machine, deque, simulation, reverse-engineering
puzzle: A small assembly program with snd and rcv. Part 1 reads them as sounds and wants the first frequency recovered; part 2 runs two copies that send values to each other and counts how many values program 1 sends before both are waiting.
---

A small machine: `set`, `add`, `mul`, `mod`, `jgz` (jump if greater than zero), `snd` and `rcv`. One `Machine` class runs both parts.

- **Part 1:** `snd` plays a sound and `rcv` recovers the last one, but only when its register is not 0. Run until the first such `rcv`: 3,423.
- **Part 2:** two copies (p = 0 and p = 1) send values to each other's `deque`, and `rcv` waits for a value. Each copy runs until it blocks; they alternate until both queues are empty, which is deadlock. Program 1 sends 7,493 values.

Read closely, the program is a bubble sort. Program 0 makes 127 pseudo-random numbers, and the two programs pass the list back and forth, each pass carrying the smallest remaining value to the end. Once a whole round changes nothing they both wait for good: 60 rounds, 59 × 127 values from program 1. The page shows the list after each round.

The solution used to run at module level. It now has `read_program`, `part1` and `part2` functions (with a trace hook for the page), and `Machine` takes the program. The main checks the puzzle's two examples (`test.txt`: 4; `test2.txt`: 3) first.
