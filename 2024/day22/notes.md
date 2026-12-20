---
algorithms: bit-manipulation, hash-map, simulation
---

Each step mixes (XOR) and prunes (mod 2^24) three shifted copies of the secret. numpy runs every buyer at once.

For part 2:

1. Code each run of four price changes as one number below 19^4.
2. For each buyer, keep only the first time each code appears.
3. Add those prices into a total per code, and take the largest total.
