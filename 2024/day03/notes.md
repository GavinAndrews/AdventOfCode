---
algorithms: regex
puzzle: Corrupted memory hides genuine mul(X,Y) instructions among junk. Part 1 adds up their products; part 2 obeys do() and don't() switches that turn them on and off.
---

One regular expression finds every `mul(X,Y)` with 1 to 3 digit numbers, and every `do()` and `don't()`, in the order they appear. Part 1 adds every product. Part 2 walks the matches with a switch that `do()` turns on and `don't()` turns off.
