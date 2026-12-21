---
algorithms: bfs, sets
puzzle: A fancy microwave's buttons append digits, multiply, divide, replace digits and more, on a four-digit display that starts at 0. Part 1 sums every number reachable in at most three presses; part 2 every number reachable at all.
---

Each button is a small class with a `press(value)` method: append digits, multiply, divide, replace digits, convert to octal, backspace. The reachable displays are found by breadth-first search over values: press every button on every value from the last round, and keep only values not seen before.

Part 1 caps the number of presses. Part 2 allows any number but caps the display at four digits, so the search ends once no new value appears. A self-test checks the worked example's table of numbers and button sequences.
