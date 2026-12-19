"""Build dumbo-octopus.html: run ../day11.py on the example and on the real input, and inject into
template.html the starting grid, the number of flashes on every step up to the first one where
they all flash (from day11.py's own step()) and both answers.

The page re-runs the steps itself, flash wave by flash wave, and checks its counts against these.

Run from anywhere:  python build.py
"""
import contextlib
import io
import json
import os
import runpy
import shutil
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
SCRIPT = os.path.join(DAY_DIR, "day11.py")


def solve(input_path):
    """Run day11.py on input_path (it reads input.txt from the current directory)."""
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
    return ns, [int(printed["Part 1"]), int(printed["Part 2"])]


def dataset(name, input_path):
    ns, answers = solve(input_path)
    start, step = ns["start"], ns["step"]
    energy = dict(start)
    counts = [len(step(energy)) for _ in range(answers[1])]
    assert sum(counts[:100]) == answers[0] and counts[-1] == len(start) and len(start) not in counts[:-1]
    H, W = max(r for r, _ in start) + 1, max(c for _, c in start) + 1
    print(f"{name}: {H}x{W}; {answers[0]} flashes in 100 steps, all flash on step {answers[1]}")
    return {"name": name, "rows": ["".join(str(start[r, c]) for c in range(W)) for r in range(H)],
            "counts": counts, "answers": answers}


data = {"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
        "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))}

with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
    html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "dumbo-octopus.html")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
print("wrote", out, f"({os.path.getsize(out):,} bytes)")
