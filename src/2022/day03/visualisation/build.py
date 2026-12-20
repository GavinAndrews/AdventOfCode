"""Build rucksacks.html for 2022 Day 3.

day03.py ends by asserting its answers for the real input, so the build runs
it with those last two lines removed, in a scratch folder whose input.txt is
the example or the real input, and calls its part_1() and part_2() itself.
The page recomputes both (checked against these):

1. Priorities: a..z are 1..26 and A..Z are 27..52.
2. Part 1: split each rucksack into two equal halves; exactly one item type
   is in both. Add up its priorities.
3. Part 2: take the rucksacks three at a time; exactly one item type, the
   badge, is in all three. Add up the badges' priorities.
"""
import contextlib
import io
import json
import os
import re
import shutil
import tempfile
import warnings

warnings.filterwarnings("ignore", category=SyntaxWarning)  # day03.py has "\d" in plain strings

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
src = open(os.path.join(DAY_DIR, "day03.py"), encoding="utf-8").read()
src = "\n".join(l for l in src.splitlines() if not l.startswith("assert part_"))


def dataset(path):
    old = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(path, os.path.join(tmp, "input.txt"))
        os.chdir(tmp)
        try:
            ns = {"__name__": "day03"}
            with contextlib.redirect_stdout(io.StringIO()):
                exec(src, ns)
                answers = [ns["part_1"](), ns["part_2"]()]
        finally:
            os.chdir(old)
    return {"sacks": [l.strip() for l in open(path) if l.strip()], "answers": answers}


recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day03.txt"), encoding="utf-8").read())]
ex = dataset(os.path.join(DAY_DIR, "test.txt"))
assert ex["answers"] == [157, 70], ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"))
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"])

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "rucksacks.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
