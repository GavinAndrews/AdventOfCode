"""Build space-stoichiometry.html: the reactions as layers from FUEL down to ORE, what one FUEL takes and leaves over, and part 2's
binary search.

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
SCRIPT = os.path.join(DAY_DIR, "day14.py")


def solve(input_path):
    """Run day14.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "space-stoichiometry.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The page draws the reactions; this works out the amounts for one FUEL by going down the
# reactions in topological order (every chemical's whole demand is known before it is made),
# checks that against day14.py's calculate_ore_requirement(), and logs part 2's search.
import math

fns = runpy.run_path(SCRIPT)


def amounts(recipe_map, fuel=1):
    order, seen = [], set()
    def visit(c):
        if c in seen or c == "ORE":
            return
        seen.add(c)
        for _, i in recipe_map[c].inputs:
            visit(i)
        order.append(c)
    visit("FUEL")
    need, made = {"FUEL": fuel}, {}
    for c in reversed(order):  # FUEL first, each chemical after everything that uses it
        r = recipe_map[c]
        batches = math.ceil(need.get(c, 0) / r.outputs[0])
        made[c] = batches * r.outputs[0]
        for n, i in r.inputs:
            need[i] = need.get(i, 0) + n * batches
    return need, made


def dataset(name):
    fns["read_file"](os.path.join(DAY_DIR, name))
    rm = fns["recipe_map"]
    need, made = amounts(rm)
    one = fns["calculate_ore_requirement"](1)
    assert need["ORE"] == one, (name, need["ORE"], one)
    calls = []
    real = fns["calculate_ore_requirement"]
    def logged(n, _real=real):
        ore = _real(n)
        calls.append([n, ore])
        return ore
    fns["max_fuel"].__globals__["calculate_ore_requirement"] = logged
    most = fns["max_fuel"]()
    fns["max_fuel"].__globals__["calculate_ore_requirement"] = real
    return {"reactions": [[r.outputs[0], c, [[n, i] for n, i in r.inputs]] for c, r in rm.items()],
            "need": need, "made": made, "search": calls, "answers": [one, most]}


data = {"example": dataset("test.txt"), "example2": dataset("test2.txt"), "example3": dataset("test3.txt"),
        "example4": dataset("test4.txt"), "example5": dataset("test5.txt"), "input": dataset("input.txt")}
assert data["example3"]["answers"] == [13312, 82892753]
assert data["input"]["answers"] == [504284, 2690795], data["input"]["answers"]
print({k: v["answers"] for k, v in data.items()})
write(data)
