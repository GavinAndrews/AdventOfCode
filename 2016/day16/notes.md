---
algorithms: bit-manipulation, simulation
puzzle: Data for a disk is grown with a dragon curve, a then 0 then a reversed and flipped, until the disk is full, and cut to size. Its checksum pairs up bits (1 if they match) over and over until the length is odd; part 1 fills a 272-bit disk, part 2 one of 35,651,584 bits.
---

Written in Kotlin, working on a `java.util.BitSet` in place.

- **Fill:** the data a grows to a + 0 + (a reversed, every bit flipped), the dragon curve, until it is at least the disk's size; then it is cut to size.
- **Checksum:** replace each pair of bits with 1 if they match and 0 if not, again and again while the length is even. Each final digit is therefore 1 exactly when its block of the disk has an even number of 1s.
- **Part 1:** 272 bits (17 × 16) give `10010110010011110`.
- **Part 2:** 35,651,584 bits (17 × 2^21) give `01101011101100011`. The BitSet handles 37 million bits easily.

`Day16Test.kt` checks both answers. The puzzle's example (`10000` on a 20-bit disk, checksum `01100`) is now in `test.txt`. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats both steps in Python, and checks the example and both answers.
