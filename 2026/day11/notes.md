---
algorithms: intervals, reverse-engineering
puzzle: A program for a computer with one accumulator uses two kinds of instruction, each with an optional condition. Part 1 runs it on item number 2026 to get a location; part 2 reads the program the other way round and counts the locations that give item 2026.
---

The program is a straight list of `acc = acc + X` or `acc = X - acc` lines, some guarded by `if acc < Y`. Part 1 just runs it.

Part 2 counts every starting value that ends at 2026, and the constants are about 10^14. Running the number line forwards splits it into pieces that double at every guarded fold.

Running backwards works instead. Keep the set of values that will end at 2026 as merged intervals. Undo each line: shift for `+ X`, flip for `X - acc`. For a guarded line, the set before it is `(undo(T) & guard) | (T - guard)`. Touching intervals merge, so the set stays small (at most about 100k intervals), and the answer is its total size.
