---
algorithms: input-structure, backtracking, brute-force
puzzle: Presents of odd shapes must be packed into regions under trees, turned and flipped as needed. The single part counts the regions that can fit all their presents.
---

Packing presents into a region is hard in general, but two cheap bounds settle every region of the real input:

- **Too small:** the presents' cells add up to more than the region's area.
- **Easily big enough:** every shape fits in a 3x3 square, so if the region holds at least as many separate 3x3 blocks as there are presents, it fits.

Only the example's regions fall between the bounds. For those, a backtracking placement search, with a memo of failed states, decides whether they fit.
