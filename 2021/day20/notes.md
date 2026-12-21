---
algorithms: cellular-automaton, sets
puzzle: An image is enhanced by looking up each pixel's 3 × 3 neighbourhood in a 512-character algorithm, on an infinite canvas. Part 1 counts the lit pixels after 2 enhancements, part 2 after 50.
---

Each pixel's 3x3 neighbourhood forms a 9-bit index into the enhancement string. The image is infinite, and in the real input, index 0 is lit. So the whole background flips every step, and it has to be tracked as a separate value alongside the finite rectangle.
