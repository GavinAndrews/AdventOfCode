"""Build handshake.html for 2020 Day 25.

day25.py has the two public keys written into it (and day25b.py the loop
sizes it found), so this solves the day afresh from input.txt the same way,
and checks it against the puzzle's worked example (loop sizes 8 and 11,
encryption key 14897079). day25.txt has no recorded answer, so for the real
input the check is that both sides of the handshake agree:

1. Transforming subject number s with loop size L is s^L mod 20201227: start
   at 1 and multiply by s, L times.
2. Each public key is 7 transformed by that device's secret loop size. Find
   the loop sizes by multiplying by 7 until each public key comes up (the
   values look random, so there is no shortcut: this is a discrete
   logarithm).
3. The encryption key is the door's public key transformed with the card's
   loop size, which must equal the card's public key transformed with the
   door's: both are 7^(card loop * door loop).
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
MOD = 20201227


def loops(card, door):
    n, k, found = 1, 0, {}
    while len(found) < 2:  # step 2
        k += 1
        n = n * 7 % MOD
        for name, key in (("card", card), ("door", door)):
            if n == key and name not in found:
                found[name] = k
    return found["card"], found["door"]


def dataset(card, door):
    a, b = loops(card, door)
    key = pow(door, a, MOD)  # step 3
    assert key == pow(card, b, MOD) == pow(7, a * b, MOD)
    return {"card": card, "door": door, "cardLoop": a, "doorLoop": b, "key": key}


ex = dataset(5764801, 17807724)
assert (ex["cardLoop"], ex["doorLoop"], ex["key"]) == (8, 11, 14897079), ex
card, door = map(int, open(os.path.join(DAY_DIR, "input.txt")).read().split())
inp = dataset(card, door)
print("example", ex, "input", inp)

data = {"example": ex, "input": inp}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "handshake.html")
open(out, "w", encoding="utf-8", newline="\n").write(html)
print("wrote", out)
