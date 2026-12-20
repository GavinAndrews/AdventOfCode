"""Build workshop.html: run ../day12.py, keep the door tables of every room type at every level,
and inject them (with the room diagrams) into template.html, for the input and the example.

The page never builds the map. It draws whatever is on screen by walking down the levels, and
rebuilds the shortest path inside a block only when that block is big enough to open. The
tables are all it needs: a 4x4 table of middle-door distances per room type per level, where
level 0 is a mundane room and level EXPANSIONS + 1 is the whole workshop.

Run from anywhere:  python build.py
"""
import contextlib
import io
import json
import os
import re
import runpy

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)

os.chdir(DAY_DIR)  # day12.py reads input.txt from the current directory
with contextlib.redirect_stdout(io.StringIO()) as out:
    ns = runpy.run_path("day12.py")
mundane_table, block_table, SIDES, INF = (ns[k] for k in ("mundane_table", "block_table", "SIDES", "INF"))
EXPANSIONS = ns["EXPANSIONS"]
part1 = int(out.getvalue().split("Part 1:")[1])


def parse(path):  # the same parsing as day12.py
    with open(path) as f:
        parts = re.split(r'Room "(.)":', f.read())[1:]
    rooms = {}
    for name, body in zip(parts[::2], parts[1::2]):
        recursive, mundane = (chunk.split() for chunk in body.strip().split("\n\n"))
        rooms[name] = (recursive, mundane)
    return rooms


def dataset(path, label):
    rooms = parse(path)
    tables = {name: mundane_table(m) for name, (_, m) in rooms.items()}
    levels = [tables]
    for _ in range(EXPANSIONS + 1):
        tables = {name: block_table(r, tables) for name, (r, _) in rooms.items()}
        levels.append(tables)
    flat = [{name: [None if t[a, b] == INF else t[a, b] for a in SIDES for b in SIDES]
             for name, t in lv.items()} for lv in levels]
    return {
        "label": label,
        "n": len(rooms["T"][0]),       # recursive diagrams are n x n
        "m": len(rooms["T"][1]),       # mundane diagrams are m x m
        "rooms": {name: {"rec": r, "mun": m} for name, (r, m) in rooms.items()},
        "tables": flat,
        "answer": levels[-1]["T"]["L", "R"],
    }


real = dataset("input.txt", "Input")
example = dataset("test.txt", "Example")
assert real["answer"] == part1, "tables disagree with day12.py"
assert example["answer"] == 19472200, "example disagrees with the puzzle text"

data = {"sets": [real, example], "expansions": EXPANSIONS}
with open(os.path.join(HERE, "template.html"), encoding="utf-8") as f:
    page = f.read()
assert "/*DATA*/null" in page
page = page.replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
with open(os.path.join(HERE, "workshop.html"), "w", encoding="utf-8") as f:
    f.write(page)
print(f"workshop.html: input {real['answer']:,} steps, example {example['answer']:,} steps")
