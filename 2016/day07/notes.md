---
algorithms: parsing, brute-force
---

Written in Kotlin. Each address is split at the brackets, so the parts alternate between ordinary (supernet) text and [hypernet] text. Each part is scanned for ABBAs (`xyyx`, x ≠ y) and ABAs (`xyx`, x ≠ y).

- **Part 1 (TLS):** an ABBA outside the brackets and none inside. 105 addresses.
- **Part 2 (SSL):** some ABA outside the brackets has its BAB (`yxy`) inside. 258 addresses. Only 10 addresses support both.

`Day7Test.kt` runs the input and the SSL example (`test2.txt`); the TLS example is in `test.txt`. The tests print the counts rather than check them. There is no Kotlin compiler on the machine that builds the page, so the page's build repeats the checks in Python, and checks both examples and both answers.
