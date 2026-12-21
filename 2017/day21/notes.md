---
algorithms: grid, hash-map, simulation
puzzle: A fractal art program grows a 3 × 3 pattern by splitting it into 2 × 2 or 3 × 3 squares and replacing each by its rule's larger output, matching rotations and flips. Part 1 counts the pixels on after 5 iterations, part 2 after 18.
---

The art starts as a 3 × 3 glider. Each iteration splits the grid into 2 × 2 squares if its size is even, else 3 × 3, and replaces every square with its rule's output, one size larger.

A rule matches any rotation or flip of its pattern. So when reading the rules, the solution stores all 8 versions of each pattern, keyed by the pattern's bytes and size. Then each square is a single dictionary lookup on `square.tobytes()`, and `np.block` joins the outputs back into the next grid.

- **Part 1:** pixels on after 5 iterations (18 × 18): 173.
- **Part 2:** after 18 iterations the grid is 2,187 × 2,187, still fine with numpy: 2,456,178 pixels on, about 51%.

The solution used to run at module level. It now has `read_rules`, `enhance` and `pixels_on` functions, and the main checks the puzzle's example (`test.txt`: 12 after 2 iterations) first.
