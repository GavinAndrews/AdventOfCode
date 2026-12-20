---
algorithms: intervals, reverse-engineering
---

The program is a straight list of `acc = acc + X` or `acc = X - acc` lines, some guarded by `if acc < Y`. Part 1 just runs it.

Part 2 counts every starting value that ends at 2026, and the constants are about 10^14. Running the number line forwards splits it into pieces that double at every guarded fold.

Running backwards works instead. Keep the set of values that will end at 2026 as merged intervals. Undo each line: shift for `+ X`, flip for `X - acc`. For a guarded line, the set before it is `(undo(T) & guard) | (T - guard)`. Touching intervals merge, so the set stays small (at most about 100k intervals), and the answer is its total size.
