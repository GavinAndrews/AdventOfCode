import fileinput
import math
import re

ingredients = [list(map(int, re.findall(r"-?\d+", line))) for line in fileinput.input("input.txt") if line.strip()]

# Part 1: the best cookie score from 100 teaspoons of ingredients.
#
# 1. Each ingredient has capacity, durability, flavor, texture and
#    calories. A recipe is how many teaspoons of each, adding up to 100.
# 2. A recipe's score multiplies together the four property totals (not
#    calories), each counted as 0 if negative.
# 3. With 4 ingredients there are only C(103, 3) = 176,851 recipes, so try
#    them all.
#
# Part 2: the best score among recipes with exactly 500 calories.


def recipes(n, total):  # step 3: every way to split total teaspoons among n ingredients
    if n == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in recipes(n - 1, total - first):
            yield (first, *rest)


best = best_500 = 0
for amounts in recipes(len(ingredients), 100):
    totals = [sum(a * ing[k] for a, ing in zip(amounts, ingredients)) for k in range(5)]
    score = math.prod(max(0, t) for t in totals[:4])  # step 2
    best = max(best, score)
    if totals[4] == 500:
        best_500 = max(best_500, score)
print("Part 1:", best)
print("Part 2:", best_500)
