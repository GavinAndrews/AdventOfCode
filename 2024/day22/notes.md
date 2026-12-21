---
algorithms: bit-manipulation, hash-map, simulation
puzzle: Each buyer's secret number changes 2000 times by a mix of shifts and XORs, and its last digit is a price. Part 1 sums the 2000th secrets; part 2 finds the sequence of four price changes that earns the most bananas.
---

Each step mixes (XOR) and prunes (mod 2^24) three shifted copies of the secret. numpy runs every buyer at once.

For part 2:

1. Code each run of four price changes as one number below 19^4.
2. For each buyer, keep only the first time each code appears.
3. Add those prices into a total per code, and take the largest total.
