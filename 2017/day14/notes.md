---
algorithms: hashing, bit-manipulation, grid, networkx, connected-components
puzzle: A 128 × 128 disk grid's rows are the bits of knot hashes (Day 10) of the key and the row number. Part 1 counts the used squares; part 2 counts the regions of adjoining used squares.
---

Row r of the 128 × 128 disk is the knot hash (day 10) of the key followed by `-r`, read as 128 bits, with 1 meaning used. The knot hash uses the key's character codes plus 17, 31, 73, 47, 23 as lengths. It runs 64 rounds of reversing sections of a 256-element circular list, then XORs each block of 16 numbers into one of 16 bytes.

- **Part 1:** the total of the rows' `bit_count()`: 8,140 used squares, almost exactly half.
- **Part 2:** the used squares as a subgraph of `nx.grid_2d_graph(128, 128)`, whose connected components are the regions: 1,182. The largest has 218 squares, and 554 are single squares.

The solution used to run at module level. It now has `read_key`, `disk_rows`, `part1` and `regions` functions, and the main checks the puzzle's example (`test.txt`, key flqrgnkx: 8108 and 1242) first.
