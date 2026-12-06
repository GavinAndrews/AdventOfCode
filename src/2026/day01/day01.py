import fileinput
from collections import Counter
from math import prod

lines = list(fileinput.input(files="input.txt"))
numbers = list(map(int, lines))

occ = Counter(numbers)
product_most = prod(n for n, _ in occ.most_common(3))
print(product_most)

product_least = prod(n for n, _ in occ.most_common()[-3:])
print(product_least)
