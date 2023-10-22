import fileinput

import numpy as np
from scipy.signal import convolve


def evolve(a, n=6):
    kernel = np.ones((3,) * a.ndim, dtype=a.dtype)
    kernel[(1,) * a.ndim] = 0  # hollow center
    for _ in range(n):
        C = convolve(a, kernel)
        a = np.pad(a, pad_width=1)
        a = ((a == 1) & ((C == 2) | (C == 3))) | ((a == 0) & (C == 3))
        a = a.astype(int)
    return a


lines = [*fileinput.input(files="input.txt")]
data = "".join(lines)

a0 = (np.array([[*r] for r in data.splitlines()]) == "#").astype(int)
print("part a:", evolve(a0[..., None]).sum())
print("part b:", evolve(a0[..., None, None]).sum())
