"""Build operation-order.html for 2020 Day 18.

day18.py parses with ply (lex and yacc), which is not installed here, so this
evaluates the homework afresh and checks the answers recorded in day18.txt
and the examples' values (71, 51, 26, 437, 12240, 13632 in part 1 and 231,
51, 46, 1445, 669060, 23340 in part 2):

1. Find an innermost pair of brackets (or the whole line when none are
   left): a flat run of numbers joined by + and *.
2. Part 1: + and * have the same precedence, so do the leftmost operation
   first. Part 2: + binds tighter, so do the leftmost + if there is one,
   else the leftmost *.
3. Replace that operation by its value (and a bracketed single number by the
   number), and repeat until one number is left.

day18.py gets the same effect from yacc's precedence table: ('left', 'PLUS',
'TIMES') on one level for part 1, and TIMES below PLUS for part 2.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)


def evaluate(line, part):
    toks = re.findall(r"\d+|[+*()]", line)
    while len(toks) > 1:
        # step 1: an innermost group
        if "(" in toks:
            close = toks.index(")")
            open_ = max(i for i in range(close) if toks[i] == "(")
            lo, hi = open_ + 1, close
        else:
            lo, hi = 0, len(toks)
        if hi - lo == 1:  # step 3: (n) -> n
            toks[open_:close + 1] = [toks[lo]]
            continue
        ops = [i for i in range(lo, hi) if toks[i] in "+*"]
        i = ops[0] if part == 1 else next((j for j in ops if toks[j] == "+"), ops[0])  # step 2
        a, b = int(toks[i - 1]), int(toks[i + 1])
        toks[i - 1:i + 2] = [str(a + b if toks[i] == "+" else a * b)]
    return int(toks[0])


def dataset(name):
    lines = [l.strip() for l in open(os.path.join(DAY_DIR, name)) if l.strip()]
    v1, v2 = [evaluate(l, 1) for l in lines], [evaluate(l, 2) for l in lines]
    return {"lines": lines, "v1": [str(v) for v in v1], "v2": [str(v) for v in v2], "answers": [str(sum(v1)), str(sum(v2))]}


ex = dataset("test.txt")
assert ex["v1"] == ["71", "51", "26", "437", "12240", "13632"], ex["v1"]
assert ex["v2"] == ["231", "51", "46", "1445", "669060", "23340"], ex["v2"]
recorded = re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day18.txt"), encoding="utf-8").read())
inp = dataset("input.txt")
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"])
data = {"example": ex, "input": inp}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "operation-order.html")
open(out, "w", encoding="utf-8", newline="\n").write(html)
print("wrote", out, f"({len(html):,} bytes)")
