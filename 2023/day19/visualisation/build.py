"""Build workflows.html for 2023 Day 19.

day19.py (part 1) and day19b.py (part 2) print bare numbers, and the page
needs the splits themselves, so this solves the day again and checks the
answers recorded in day19.txt and the example's 19114 and 167409079868000:

1. Part 1: send each part through the workflows from "in": the first rule
   whose test passes says where to go next, until A or R.
2. Part 2: send the whole box of ratings (x, m, a, s each 1-4000) instead.
   Each rule cuts the box in two along one rating: the part that passes goes
   to the rule's target, the rest carries on to the next rule. Every box that
   reaches A is accepted; their volumes add up to the answer, since they
   never overlap.

The tree of cuts goes to the page, drawn as an icicle: each row is one step
deeper, each node as wide as its share of the 4000^4 combinations.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
RATINGS = "xmas"


def parse(path):
    flows_text, parts_text = open(path).read().strip().split("\n\n")
    flows = {}
    for line in flows_text.splitlines():
        name, body = line.rstrip("}").split("{")
        rules = []
        for r in body.split(","):
            m = re.fullmatch(r"([xmas])([<>])(\d+):(\w+)", r)
            rules.append((m.group(1), m.group(2), int(m.group(3)), m.group(4)) if m else (None, None, None, r))
        flows[name] = rules
    parts = [list(map(int, re.findall(r"\d+", l))) for l in parts_text.splitlines()]
    return flows, parts


def route(flows, part):  # step 1
    name, path = "in", ["in"]
    while name not in "AR":
        for k, op, v, target in flows[name]:
            if k is None or (part[RATINGS.index(k)] < v if op == "<" else part[RATINGS.index(k)] > v):
                name = target
                break
        path.append(name)
    return path


def tree(flows, name, box, cond):  # step 2
    vol = 1
    for lo, hi in box:
        vol *= max(0, hi - lo + 1)
    node = {"n": name, "c": cond, "v": vol, "box": [list(b) for b in box], "k": []}
    if name in "AR" or vol == 0:
        return node
    rest = [list(b) for b in box]
    for k, op, v, target in flows[name]:
        if k is None:
            node["k"].append(tree(flows, target, rest, "otherwise"))
            break
        i = RATINGS.index(k)
        lo, hi = rest[i]
        yes, no = [list(b) for b in rest], [list(b) for b in rest]
        if op == "<":
            yes[i], no[i] = [lo, min(hi, v - 1)], [max(lo, v), hi]
        else:
            yes[i], no[i] = [max(lo, v + 1), hi], [lo, min(hi, v)]
        node["k"].append(tree(flows, target, yes, f"{k}{op}{v}"))
        rest = no
    return node


def accepted(node):
    return node["v"] if node["n"] == "A" else sum(accepted(k) for k in node["k"])


def dataset(path):
    flows, parts = parse(path)
    routes = [route(flows, p) for p in parts]
    p1 = sum(sum(p) for p, r in zip(parts, routes) if r[-1] == "A")
    t = tree(flows, "in", [[1, 4000]] * 4, "start")
    return {"parts": parts, "routes": routes, "tree": t, "flows": {k: [list(r) for r in v] for k, v in flows.items()},
            "answers": [p1, accepted(t)]}


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day19.txt"), encoding="utf-8").read())]
ex = dataset(os.path.join(DAY_DIR, "test.txt"))
assert ex["answers"] == [19114, 167409079868000], ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"))
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"], len(inp["flows"]), "workflows")


def stringify(node):  # volumes pass 2^53
    node["v"] = str(node["v"])
    for k in node["k"]:
        stringify(k)


for d in (ex, inp):
    stringify(d["tree"])
    d["answers"] = [str(a) for a in d["answers"]]
data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "workflows.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
