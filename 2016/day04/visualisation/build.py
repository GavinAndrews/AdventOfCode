"""Build security-through-obscurity.html: every room sorted into real and decoy, its letter counts and checksum, and its name decrypted by its
sector ID.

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
SCRIPT = os.path.join(DAY_DIR, "day04.py")


def solve(input_path):
    """Run day04.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "security-through-obscurity.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day4.kt), and there is no Kotlin compiler here, so this build repeats it in
# Python: a room is real if its checksum is its five most common letters, ties broken alphabetically.
# Part 1 sums the sector IDs of the real rooms; part 2 decrypts each real name by shifting every letter
# forward by the sector ID, and finds the room where North Pole objects are stored.
import re
from collections import Counter


def check(line):
    name, sector, given = re.match(r"([a-z-]+)-(\d+)\[([a-z]+)\]", line).groups()
    counts = Counter(name.replace("-", ""))
    top = sorted(counts, key=lambda ch: (-counts[ch], ch))
    sector = int(sector)
    plain = "".join(" " if ch == "-" else chr((ord(ch) - 97 + sector) % 26 + 97) for ch in name)
    return {"name": name, "sector": sector, "given": given, "checksum": "".join(top[:5]), "real": "".join(top[:5]) == given,
            "counts": [[ch, counts[ch]] for ch in top], "plain": plain}


def dataset(name, label):
    rooms = [check(l.strip()) for l in open(os.path.join(DAY_DIR, name)) if l.strip()]
    north = next((r["sector"] for r in rooms if r["real"] and "northpole" in r["plain"].replace(" ", "")), None)
    return {"label": label, "rooms": rooms, "answers": [sum(r["sector"] for r in rooms if r["real"]), north]}


assert check("qzmt-zixmtkozy-ivhz-343[zimth]")["plain"] == "very encrypted name"
data = {"example": dataset("test.txt", "Example"), "input": dataset("input.txt", "Your input")}
assert [r["real"] for r in data["example"]["rooms"]] == [True, True, True, False] and data["example"]["answers"][0] == 1514
assert data["input"]["answers"] == [137896, 501]
write(data)
