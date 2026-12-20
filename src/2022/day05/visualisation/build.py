"""Build supply-stacks.html for 2022 Day 5.

day05.py ends by asserting its answers for the real input, so the build runs
it with those last two lines removed, in a scratch folder whose input.txt is
the example or the real input, and calls its part_1() and part_2() itself.
The page replays the moves (checked against these) and draws the stacks:

1. Read the drawing: each stack is a column of [X] crates, top first.
2. Part 1 (CrateMover 9000): "move n from a to b" moves the crates one at a
   time, so the n crates arrive in reverse order.
3. Part 2 (CrateMover 9001): the n crates move together and keep their order.
4. The answer is the top crate of each stack, read left to right.
"""
import contextlib
import io
import json
import os
import re
import shutil
import tempfile
import warnings

warnings.filterwarnings("ignore", category=SyntaxWarning)  # day05.py has "\d" in plain strings

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
src = open(os.path.join(DAY_DIR, "day05.py"), encoding="utf-8").read()
src = "\n".join(l for l in src.splitlines() if not l.startswith("assert part_"))


def dataset(path):
    old = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(path, os.path.join(tmp, "input.txt"))
        os.chdir(tmp)
        try:
            ns = {"__name__": "day05"}
            with contextlib.redirect_stdout(io.StringIO()):
                exec(src, ns)
                answers = [ns["part_1"](), ns["part_2"]()]
        finally:
            os.chdir(old)
    return {"text": open(path).read(), "answers": answers}


recorded = [x for x in re.findall(r"Your puzzle answer was (\w+)", open(os.path.join(DAY_DIR, "day05.txt"), encoding="utf-8").read())]
ex = dataset(os.path.join(DAY_DIR, "test.txt"))
assert ex["answers"] == ["CMZ", "MCD"], ex["answers"]
inp = dataset(os.path.join(DAY_DIR, "input.txt"))
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"])

data = {"example": dict(ex, name="example"), "input": dict(inp, name="input")}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "supply-stacks.html")
open(out, "w", encoding="utf-8").write(html)
print(f"wrote {out} ({len(html):,} bytes)")
