---
algorithms: brute-force
puzzle: A printer repeats a list of colour instructions to make barcodes. Part 1 totals the fewest instructions needed for each barcode; part 2 wants the fewest to reprint one giant barcode.
---

For each candidate period `p`, check that every `p`-th character, from each offset, is one colour, with `?` matching anything. The first period that works is the shortest pattern. Part 2 runs the same test on all the lines joined into one string.
