---
algorithms: sorting, counting-not-listing, dynamic-programming, regex
puzzle: A bag of joltage adapters chains from the outlet to the device in steps of 1 to 3 jolts. Part 1 multiplies the counts of 1- and 3-jolt steps using them all; part 2 counts every valid arrangement.
---

Sort the adapters and add the outlet (0) and the device (3 above the largest). Every gap in the chain is then 1 or 3.

**Part 1** counts the two kinds of gap and multiplies them, in one line of `zip` and `prod`.

**Part 2** counts the valid arrangements without listing them. An adapter either side of a 3-gap must stay, so the chain falls into independent runs of 1-gaps. The solution writes the gaps as a string of digits and finds the runs with the regex `1{2,}`. A run of length `L` can drop none, one or two of its `L-1` inner adapters, giving `1 + C(L-1,1) + C(L-1,2)` ways. Dropping three in a row would leave a gap of 4. The formula is only right for runs up to 4 long, and the inputs never have a longer one. The answer is the product over the runs, `2^7 × 4^9 × 7^8` for this input.

The general method is a dynamic program, `ways[i] = sum of ways[j]` over the adapters `j` within 3 jolts below `i`. The visualisation checks the answer that way too.
