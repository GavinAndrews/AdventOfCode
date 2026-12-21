---
algorithms: intcode, grid, backtracking, networkx
puzzle: An Intcode camera shows the scaffolding outside the ship. Part 1 sums the alignment parameters of the scaffold intersections; part 2 steers the vacuum robot along all of it with a main routine and three short movement functions, and reads the dust collected.
---

The Intcode program is a camera on the scaffolding, and its ASCII output is the map.

- **Part 1:** an intersection is a scaffold tile with scaffold on all four sides. The answer is the sum of x·y over them.
- **Part 2:** the vacuum robot must cover the whole scaffold. The solution walks the path: straight on while it can, else turn right, else left. That gives moves like R10 and L4. The robot only accepts a main routine of calls to three movement routines A, B and C, each at most 20 characters. These were found by hand from the printed path and are written in the code with the split shown in a comment. Running the program again with `memory[0] = 2` and the routines, its last output is the dust collected.

`part1()` draws the camera view in a `graphics` window; the import is optional, so the solution runs without it. It also builds a `networkx` graph of the scaffold and checks whether it is Eulerian.

`test.txt` and `test2.txt` are the puzzle's two maps, taken from its text. The visualisation's build checks the first's alignment (76) and the second's path. It splits that path into routines with a small search (every length for A, then B, then C, with the 20-character limits). For the real input it uses the hand-made routines, checking that they expand to the walked path.
