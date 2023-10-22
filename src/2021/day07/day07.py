import fileinput

import re

#lines = list(fileinput.input(files="test.txt"))
lines = list(fileinput.input(files="input.txt"))
numbers = list(map(lambda n : int(n), lines[0].strip().split(",")))
print(numbers)


def cost(n):
    return int((n*(n+1))/2)


part = 2

min_limit = min(numbers)
max_limit = max(numbers)

best_score = None
best_n = None
for i in range (min_limit, max_limit+1):
    score = 0
    for n in numbers:
        if part == 1:
            score += abs(n-i)
        else:
            score += cost(abs(n - i))
    if best_score is None or score<best_score:
        best_score = score
        best_n = n

print(n, best_score)