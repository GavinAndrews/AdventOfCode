import fileinput
from collections import Counter

lines = [line.strip() for line in fileinput.input("input.txt") if line.strip()]
template = lines[0]
rules = dict(line.split(" -> ") for line in lines[1:])

# Part 1: after 10 steps of pair insertion, the most common element's count
# minus the least common's.
#
# 1. The polymer doubles in length every step (40 steps would be trillions
#    of letters), but each step only depends on which adjacent pairs there
#    are, not their order. So count pairs: a pair AB with rule AB -> C
#    becomes one AC and one CB.
# 2. Every letter except the first and last is in two pairs; the first and
#    last never change. So letter counts = (first letters of all pairs) +
#    the polymer's last letter.
#
# Part 2: the same after 40 steps.


def spread(steps):
    pairs = Counter(a + b for a, b in zip(template, template[1:]))
    for _ in range(steps):  # step 1
        nxt = Counter()
        for pair, n in pairs.items():
            if pair in rules:
                nxt[pair[0] + rules[pair]] += n
                nxt[rules[pair] + pair[1]] += n
            else:
                nxt[pair] += n
        pairs = nxt
    letters = Counter({template[-1]: 1})  # step 2
    for pair, n in pairs.items():
        letters[pair[0]] += n
    counts = letters.most_common()
    return counts[0][1] - counts[-1][1]


print("Part 1:", spread(10))
print("Part 2:", spread(40))
