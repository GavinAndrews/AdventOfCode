"""Build trench-map.html: run ../day20.py on the example and on the real input, and inject into
template.html the algorithm, the starting image, and for each of the 50 steps the number of lit
pixels inside the image's rectangle and whether the infinite background is lit, all taken from
day20.py's own enhance().

The page re-runs the enhancement itself (it is quick) so it can draw any step and explain any
pixel; it checks its counts against the ones recorded here.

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
SCRIPT = os.path.join(DAY_DIR, "day20.py")
STEPS = 50


def solve(input_path):
    """Run day20.py on input_path (it reads input.txt from the current directory)."""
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
    # enhance() reads the module-level algorithm, so this is day20.py's own enhancement.
    image = ns["parse"](ns["image_text"])
    counts, backgrounds = [len(image[0])], [image[2]]
    for _ in range(STEPS):
        image = ns["enhance"](image)
        counts.append(len(image[0]))
        backgrounds.append(image[2])
    assert counts[2] == answers[0] and counts[50] == answers[1] and not backgrounds[2] and not backgrounds[50]
    rows = ns["image_text"].split()
    print(f"{name}: {len(rows)}x{len(rows[0])} start, algorithm[0]={'#' if ns['algorithm'][0] else '.'}, "
          f"algorithm[511]={'#' if ns['algorithm'][511] else '.'}, lit after 2: {counts[2]}, after 50: {counts[50]}")
    return {"name": name, "algorithm": "".join("#" if a else "." for a in ns["algorithm"]), "rows": rows,
            "counts": counts, "background": backgrounds, "answers": answers}


data = {"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
        "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))}

with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
    html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "trench-map.html")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
print("wrote", out, f"({os.path.getsize(out):,} bytes)")
