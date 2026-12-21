---
algorithms: simulation, parsing, regex, sets
puzzle: A blueprint describes a Turing machine with a tape of 0s and 1s and a few states. The answer is the number of 1s on the tape after the given number of steps.
---

The blueprint is a Turing machine: a start state, a step count, and for every state and value under the cursor, what to write, which way to move and which state comes next. Regular expressions read it into a dict keyed by (state, value).

The run keeps the tape as a set of the positions holding 1, since the tape is unbounded in both directions and starts all 0. 12,481,997 steps take about 4 seconds. The machine drifts left over a patch of about 5,650 slots, and the number of 1s swings between roughly 3,400 and 4,500 as it sweeps back and forth. It ends at **3,362**.

The solution used to run at module level. It now has `read_blueprint` and `run` functions (with a trace hook for the page), and the main checks the puzzle's example (`test.txt`: 3) first.
