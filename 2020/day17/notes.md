---
algorithms: cellular-automaton, 3d
---

Conway's Game of Life in three and then four dimensions. The pocket is a numpy array with one axis per dimension: the input slice plus length-1 axes for z (and w). Each cycle pads the array by one on every side and counts every cell's neighbours at once, with a scipy `convolve` against a hollow 3x3x3 (or 3x3x3x3) kernel of ones. The rules are then two vectorised comparisons. The same `evolve` function serves both parts, because nothing in it depends on the number of dimensions.

`scipy` isn't installed here, so the visualisation's build sums the shifted arrays instead, which is the same convolution done by hand.
