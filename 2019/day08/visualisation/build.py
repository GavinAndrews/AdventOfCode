"""Build space-image-format.html: the image's layers, the layer with the fewest zeros, and the picture appearing as the layers stack
up.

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
SCRIPT = os.path.join(DAY_DIR, "day08.py")


def solve(input_path):
    """Run day08.py on input_path (it reads input.txt from the current directory).
    Returns its global names and its printed answers."""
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
    printed = dict(line.split(": ", 1) for line in lines if line.startswith("Part") and ": " in line)
    printed["lines"] = lines
    return ns, printed


def write(data):
    with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
        html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
    out = os.path.join(HERE, "space-image-format.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# day08.py is a script; running it (in its own folder, where it reads input.txt) leaves its
# layers, decoded rows and letter table behind. The two puzzle examples go through the same
# steps here.
import contextlib, io

cwd = os.getcwd()
os.chdir(DAY_DIR)
with contextlib.redirect_stdout(io.StringIO()) as out:
    g = runpy.run_path(SCRIPT)
os.chdir(cwd)
printed = out.getvalue()


def dataset(digits, w, h, shapes=None):
    size = w * h
    layers = [digits[i:i + size] for i in range(0, len(digits), size)]
    fewest = min(range(len(layers)), key=lambda i: layers[i].count("0"))
    image = [next(l[i] for l in layers if l[i] != "2") for i in range(size)]
    rows = ["".join("#" if image[r * w + c] == "1" else "." for c in range(w)) for r in range(h)]
    text = None
    if shapes:
        text = "".join(shapes.get("/".join(r[i:i + 4] for r in rows), "?") for i in range(0, w, 5))
    return {"w": w, "h": h, "layers": layers, "fewest": fewest, "rows": rows,
            "answers": [layers[fewest].count("1") * layers[fewest].count("2"), text]}


data = {"example": dataset("123456789012", 3, 2), "example2": dataset("0222112222120000", 2, 2),
        "input": dataset(g["digits"], g["WIDTH"], g["HEIGHT"], g["SHAPES"])}
assert data["example2"]["rows"] == [".#", "#."]
assert data["input"]["rows"] == g["rows"] and f"Part 1: {data['input']['answers'][0]}" in printed
assert data["input"]["answers"] == [2806, "ZBJAB"], data["input"]["answers"]
print({k: v["answers"] for k, v in data.items()})
write(data)
