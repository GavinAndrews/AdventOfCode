"""Build origami.html: run ../day13.py on the example and on the real input, and inject the dots,
the folds and the visible-dot count after every fold into template.html. The page animates each
fold the way step 1 of day13.py describes it: the far half swings over the line, so a dot at
distance d beyond the line lands at distance d before it.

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
SCRIPT = os.path.join(DAY_DIR, "day13.py")


def solve(input_path):
    """Run day13.py on input_path (it reads input.txt from the current directory)."""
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
    lines = out.getvalue().splitlines()
    assert lines[0].startswith("Part 1: ") and lines[1] == "Part 2:"
    return ns, int(lines[0].removeprefix("Part 1: ")), lines[2:]


def dataset(name, input_path):
    ns, part1, picture = solve(input_path)
    fold, folds = ns["fold"], ns["folds"]
    start = [tuple(map(int, line.split(","))) for line in ns["dot_block"].splitlines()]
    # The paper: each fold line is the middle of the paper it folds, so the sheet is
    # 2k + 1 wide (or high) at the first fold along that axis, and k after it.
    width = 2 * next(k for a, k in folds if a == "x") + 1
    height = 2 * next(k for a, k in folds if a == "y") + 1
    assert all(x < width and y < height for x, y in start)
    sizes, visible, dots = [[width, height]], [len(set(start))], set(start)
    for axis, k in folds:
        dots = fold(dots, axis, k)
        width, height = (k, height) if axis == "x" else (width, k)
        sizes.append([width, height])
        visible.append(len(dots))
    assert visible[1] == part1
    assert dots == ns["dots"]
    drawn = [line.rstrip() for line in picture]
    assert drawn == ["".join("#" if (x, y) in dots else " " for x in range(max(x for x, _ in dots) + 1)).rstrip()
                     for y in range(max(y for _, y in dots) + 1)]
    print(f"{name}: {len(start)} dots ({visible[0]} distinct), {len(folds)} folds, "
          f"paper {sizes[0][0]}x{sizes[0][1]} -> {sizes[-1][0]}x{sizes[-1][1]}; visible after each: {visible[1:]}")
    return {"name": name, "dots": start, "folds": folds, "sizes": sizes, "visible": visible, "picture": picture}


data = {
    "example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
    "input": dataset("input", os.path.join(DAY_DIR, "input.txt")),
}

with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
    html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "origami.html")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
print("wrote", out, f"({os.path.getsize(out):,} bytes)")
