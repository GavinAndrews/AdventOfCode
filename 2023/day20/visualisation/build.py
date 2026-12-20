"""Build pulse-counters.html for 2023 Day 20.

day20.py prints its two answers as bare numbers (and part 2 multiplies the
cycle lengths, which works because they are prime). So this simulates the
network again to lay it out, and checks both answers recorded in day20.txt:

1. Push the button: pulses are handled in the order sent (a queue).
   Flip-flops ignore high pulses and toggle on low; a conjunction remembers
   the last pulse from each input and sends low only when all are high.
2. The input is four 12-bit binary counters. The broadcaster starts four
   chains of flip-flops, each chain feeding one conjunction that fires low
   when its counter reaches a fixed value and then resets it. Those four
   feed (through inverters) the conjunction in front of rx, so rx gets a low
   pulse when all four fire on the same press: the lcm of their periods.

The page lays the network out as the four counters and replays presses.
"""
import json
import math
import os
import re
from collections import deque

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)


def parse(path):
    kind, dest = {}, {}
    for line in open(path):
        if line.strip():
            name, d = line.strip().split(" -> ")
            t = name[0] if name[0] in "%&" else ""
            name = name.lstrip("%&")
            kind[name], dest[name] = t, d.split(", ")
    return kind, dest


def run(kind, dest, presses, watch=()):
    inputs = {m: [] for m in dest}
    for m, ds in dest.items():
        for d in ds:
            inputs.setdefault(d, []).append(m)
    ff = {m: False for m in kind if kind[m] == "%"}
    mem = {m: {i: False for i in inputs[m]} for m in kind if kind[m] == "&"}
    counts, first = [0, 0], {}
    for press in range(1, presses + 1):
        q = deque([("button", False, "broadcaster")])
        while q:  # step 1
            src, high, m = q.popleft()
            counts[high] += 1
            t = kind.get(m)
            if t == "%":
                if high:
                    continue
                ff[m] = not ff[m]
                out = ff[m]
            elif t == "&":
                mem[m][src] = high
                out = not all(mem[m].values())
                if m in watch and not out and m not in first:
                    first[m] = press
            elif m == "broadcaster":
                out = high
            else:
                continue
            for d in dest[m]:
                q.append((m, out, d))
    return counts, first


def chains(kind, dest):
    """The four counters: each a list of flip-flops (low bit first) and its conjunction."""
    out = []
    for start in dest["broadcaster"]:
        bits, m = [start], start
        conj = next(d for d in dest[start] if kind.get(d) == "&")
        while True:
            nxt = [d for d in dest[m] if kind.get(d) == "%"]
            if not nxt:
                break
            m = nxt[0]
            bits.append(m)
        out.append({"bits": bits, "conj": conj, "taps": [b for b in bits if conj in dest[b]]})
    return out


kind, dest = parse(os.path.join(DAY_DIR, "input.txt"))
recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day20.txt"), encoding="utf-8").read())]
counts, _ = run(kind, dest, 1000)
p1 = counts[0] * counts[1]
cs = chains(kind, dest)
_, first = run(kind, dest, 5000, watch={c["conj"] for c in cs})
periods = [first[c["conj"]] for c in cs]
for c, p in zip(cs, periods):  # step 2: the period is the counter value its conjunction taps
    assert p == sum(1 << i for i, b in enumerate(c["bits"]) if b in c["taps"]), (c, p)
p2 = math.lcm(*periods)
assert [p1, p2] == recorded, ([p1, p2], recorded)
print("input", counts, p1, "periods", periods, p2)

data = {"kind": kind, "dest": dest, "chains": cs, "periods": periods, "answers": [p1, str(p2)], "low_high": counts}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "pulse-counters.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
