"""Build wizard-simulator-20xx.html: the cheapest winning fight replayed turn by turn: hit points, mana, the boss's health and the
effects running.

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
SCRIPT = os.path.join(DAY_DIR, "day22.py")


def solve(input_path):
    """Run day22.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "wizard-simulator-20xx.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


sol = runpy.run_path(SCRIPT)
least_mana, read_boss, SPELLS = sol["least_mana"], sol["read_boss"], sol["SPELLS"]


def replay(spells, boss, damage, hard, hp, mana):
    # Play the fight out turn by turn with the spells the search chose, recording each half-turn.
    timers, log, spent = {"shield": 0, "poison": 0, "recharge": 0}, [], 0

    def rec(who, note, cast=None):
        log.append({"who": who, "note": note, "cast": cast, "hp": hp, "mana": mana, "boss": boss, "spent": spent,
                    "timers": dict(timers)})

    def tick():
        nonlocal boss, mana
        armor = 7 if timers["shield"] else 0
        if timers["poison"]:
            boss -= 3
        if timers["recharge"]:
            mana += 101
        for k in timers:
            timers[k] = max(0, timers[k] - 1)
        return armor

    rec("start", "the fight begins")
    for name in spells:
        if hard:
            hp -= 1
        tick()
        if boss <= 0:
            rec("you", "poison finishes the boss")
            break
        cost, turns = SPELLS[name]
        assert mana >= cost and not timers.get(name)
        mana -= cost
        spent += cost
        if name == "missile":
            boss -= 4
        elif name == "drain":
            boss -= 2
            hp += 2
        else:
            timers[name] = turns
        rec("you", f"you cast {name}", name)
        if boss <= 0:
            break
        armor = tick()
        if boss <= 0:
            rec("boss", "poison finishes the boss")
            break
        hp -= max(1, damage - armor)
        rec("boss", f"the boss hits for {max(1, damage - armor)}" + (" (7 blocked by the shield)" if armor else ""))
        assert hp > 0
    assert boss <= 0
    return log, spent


def dataset(boss, damage, hard, hp, mana, label):
    spent, spells = least_mana(boss, damage, hard, hp, mana)
    log, total = replay(spells, boss, damage, hard, hp, mana)
    assert total == spent
    return {"label": label, "hard": hard, "start": [hp, mana, boss, damage], "spells": spells, "log": log, "answer": spent}


bhp, bdmg = read_boss(os.path.join(DAY_DIR, "input.txt"))
data = {"example": dataset(13, 8, False, 10, 250, "Example 1"), "example2": dataset(14, 8, False, 10, 250, "Example 2"),
        "input": dataset(bhp, bdmg, False, 50, 500, "Part 1"), "input2": dataset(bhp, bdmg, True, 50, 500, "Part 2: hard")}
assert [data[k]["answer"] for k in data] == [226, 641, 1269, 1309]
write(data)
