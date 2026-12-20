"""Build camel-cards.html for 2023 Day 7.

day07.py has `part = 1` fixed at the top, so it prints only part 1; this
solves both parts afresh and checks the answers recorded in day07.txt and the
example's 6440 and 5905:

1. A hand's type comes from its card counts, largest first: [5] five of a
   kind, [4,1] four, [3,2] full house, [3,1,1] three, [2,2,1] two pair,
   [2,1,1,1] one pair, [1,1,1,1,1] high card. Comparing those lists orders
   the types.
2. Ties are broken card by card, in the order the cards were dealt.
3. Part 2: J is a joker, the weakest card when breaking ties, but it joins
   whichever card is most common (all five jokers stay five of a kind).
4. Sort; a hand's winnings are its rank times its bid.
"""
import json
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
TYPES = [[1, 1, 1, 1, 1], [2, 1, 1, 1], [2, 2, 1], [3, 1, 1], [3, 2], [4, 1], [5]]


def kind(cards, jokers):
    counts = Counter(cards)
    j = counts.pop("J", 0) if jokers else 0  # step 3
    shape = sorted(counts.values(), reverse=True) or [0]
    shape[0] += j
    return TYPES.index(shape)  # step 1


def ranked(hands, jokers):
    order = "J23456789TQKA" if jokers else "23456789TJQKA"
    key = lambda h: (kind(h[0], jokers), [order.index(c) for c in h[0]])  # step 2
    return sorted(hands, key=key)


def dataset(path):
    hands = [(a, int(b)) for a, b in (l.split() for l in open(path) if l.strip())]
    out = {"hands": [h for h, _ in hands], "bids": [b for _, b in hands], "answers": []}
    for jokers in (False, True):
        r = ranked(hands, jokers)
        index = {h: i for i, (h, _) in enumerate(r)}
        out["answers"].append(sum((i + 1) * b for i, (_, b) in enumerate(r)))  # step 4
        out["rank" + "12"[jokers]] = [index[h] + 1 for h, _ in hands]
        out["type" + "12"[jokers]] = [kind(h, jokers) for h, _ in hands]
    return out


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day07.txt"), encoding="utf-8").read())]
ex = dataset(os.path.join(DAY_DIR, "test.txt"))
assert ex["answers"] == [6440, 5905], ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"))
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"])

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "camel-cards.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
