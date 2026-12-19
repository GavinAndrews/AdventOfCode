"""Build monad.html: run ../day24.py on the real input and inject into template.html the three
constants of each of MONAD's 14 blocks (D, A, B), the 7 digit-pair rules, both answers, and -
for checking the page's own reading of the blocks - the value of z after every block when the
real ALU program runs on each answer and on a few random model numbers.

(There is no example: the puzzle's sample programs are not MONAD.)

Run from anywhere:  python build.py
"""
import contextlib
import io
import json
import os
import random
import runpy
import shutil
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
SCRIPT = os.path.join(DAY_DIR, "day24.py")


def solve(input_path):
    """Run day24.py on input_path (it reads input.txt from the current directory)."""
    old = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(input_path, os.path.join(tmp, "input.txt"))
        os.chdir(tmp)
        try:
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                ns = runpy.run_path(SCRIPT)
        finally:
            os.chdir(old)
    printed = dict(line.split(": ") for line in out.getvalue().splitlines())
    return ns, [printed["Part 1"], printed["Part 2"]]


ns, answers = solve(os.path.join(DAY_DIR, "input.txt"))
program, run = ns["program"], ns["run"]


def z_trace(digits):
    """z after each block, from the real program (run on the first k blocks)."""
    return [run(program[:18 * k], digits[:k]) for k in range(1, 15)]


random.seed(24)
samples = answers + ["".join(random.choice("123456789") for _ in range(14)) for _ in range(6)]
checks = {s: z_trace(s) for s in samples}
assert checks[answers[0]][-1] == 0 and checks[answers[1]][-1] == 0
assert all(v < 2 ** 53 for t in checks.values() for v in t)
data = {"D": ns["D"], "A": ns["A"], "B": ns["B"], "pairs": ns["pairs"](), "answers": answers, "checks": checks,
        "template": [" ".join(line) for line in program[:18]]}
print(f"pairs {data['pairs']}; largest {answers[0]}, smallest {answers[1]}; {len(checks)} traces checked")

with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
    html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "monad.html")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
print("wrote", out, f"({os.path.getsize(out):,} bytes)")
