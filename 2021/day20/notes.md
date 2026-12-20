---
algorithms: cellular-automaton, sets
---

Each pixel's 3x3 neighbourhood forms a 9-bit index into the enhancement string. The image is infinite, and in the real input, index 0 is lit. So the whole background flips every step, and it has to be tracked as a separate value alongside the finite rectangle.
