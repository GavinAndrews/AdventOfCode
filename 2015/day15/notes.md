---
algorithms: brute-force, recursion
puzzle: A cookie recipe uses 100 teaspoons split between a few ingredients, each adding to capacity, durability, flavour, texture and calories. A recipe scores the product of the first four totals (negatives count as zero). Part 1 wants the best score; part 2 the best with exactly 500 calories.
---

Written in Python. A recipe is 100 teaspoons split among the ingredients; its score multiplies the capacity, durability, flavor and texture totals, with a negative total counting as 0.

1. With 4 ingredients there are only C(103, 3) = 176,851 ways to split 100 teaspoons. A recursive generator yields them all.
2. Score each one, and keep the best overall and the best with exactly 500 calories.

- **Part 1:** 24 Frosting, 29 Candy, 31 Butterscotch and 16 Sugar score 18,965,440.
- **Part 2:** at 500 calories, 21 Frosting, 23 Candy, 31 Butterscotch and 25 Sugar score 15,862,900.

The puzzle's two-ingredient example (62,842,880 and 57,600,000) is now in `test.txt`, and `day15.py` checks both the scores and the recipes.
