---
algorithms: hashing, brute-force
puzzle: An AdventCoin is a number that, appended to a secret key, gives an MD5 hash whose hex form starts with five zeros. Part 1 asks for the smallest such number; part 2 for the smallest giving six zeros.
---

Written in Kotlin: try n = 0, 1, 2 … and hash the secret key followed by n with Java's `MessageDigest` MD5, until the hex digest starts with enough zeros. There's no shortcut; each extra zero makes a hash 16 times rarer.

- **Part 1:** 117,946 gives the first hash with five zeros.
- **Part 2:** 3,938,038 gives the first with six.

`Day4Test.kt` checks the puzzle's two examples (abcdef, 609,043; pqrstuv, 1,048,970) and both answers. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the search in Python with `hashlib`, and checks the same values.
