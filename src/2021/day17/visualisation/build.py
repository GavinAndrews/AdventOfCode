"""Build trick-shot.html: run ../day17.py on the example and on the real input, and inject into
template.html the target area, the velocity ranges day17.py searches, and every launch that
hits: its velocity, its peak height (from day17.py's own search) and the step it lands on.

The page draws trajectories itself from the same two rules (x moves by vx, which drag pulls
towards 0; y moves by vy, which gravity lowers by 1); the build records the landing step for
each hit so the page can check its own simulation against it.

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
SCRIPT = os.path.join(DAY_DIR, "day17.py")


def solve(input_path):
    """Run day17.py on input_path (it reads input.txt from the current directory)."""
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


def landing_step(vx, vy, x1, x2, y1, y2):
    x = y = step = 0
    while x <= x2 and y >= y1:
        x, y, step = x + vx, y + vy, step + 1
        vx, vy = vx - (vx > 0), vy - 1
        if x1 <= x <= x2 and y1 <= y <= y2:
            return step
    raise AssertionError("expected a hit")


def dataset(name, input_path):
    ns, answers = solve(input_path)
    x1, x2, y1, y2 = ns["x1"], ns["x2"], ns["y1"], ns["y2"]
    found = ns["hits_found"]
    hits = [[vx, vy, peak, landing_step(vx, vy, x1, x2, y1, y2)] for (vx, vy), peak in sorted(found.items())]
    assert max(h[2] for h in hits) == answers[0] and len(hits) == answers[1]
    one_step = sum(1 for h in hits if h[3] == 1)
    print(f"{name}: target x={x1}..{x2}, y={y1}..{y2}; {len(hits)} hits ({one_step} on the first step), "
          f"highest peak {answers[0]}, longest flight {max(h[3] for h in hits)} steps")
    return {"name": name, "target": [x1, x2, y1, y2], "vx": [1, x2], "vy": [y1, -y1 - 1],
            "hits": hits, "answers": answers}


data = {
    "example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
    "input": dataset("input", os.path.join(DAY_DIR, "input.txt")),
}

with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
    html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "trick-shot.html")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
print("wrote", out, f"({os.path.getsize(out):,} bytes)")
