"""Build rpg-simulator-20xx.html: every shop loadout placed by the damage and armour it gives, which ones win, and the cheapest win
and dearest loss.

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
SCRIPT = os.path.join(DAY_DIR, "day21.py")


def solve(input_path):
    """Run day21.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "rpg-simulator-20xx.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


sol = runpy.run_path(SCRIPT)
loadouts, player_wins, read_boss, PLAYER_HP = sol["loadouts"], sol["player_wins"], sol["read_boss"], sol["PLAYER_HP"]
NAMES = {(8, 4, 0): "Dagger", (10, 5, 0): "Shortsword", (25, 6, 0): "Warhammer", (40, 7, 0): "Longsword", (74, 8, 0): "Greataxe",
         (13, 0, 1): "Leather", (31, 0, 2): "Chainmail", (53, 0, 3): "Splintmail", (75, 0, 4): "Bandedmail", (102, 0, 5): "Platemail",
         (25, 1, 0): "Damage +1", (50, 2, 0): "Damage +2", (100, 3, 0): "Damage +3", (20, 0, 1): "Defense +1",
         (40, 0, 2): "Defense +2", (80, 0, 3): "Defense +3"}

boss = read_boss(os.path.join(DAY_DIR, "input.txt"))
rows = []
for cost, dmg, arm, items in loadouts():
    rows.append([cost, dmg, arm, player_wins(PLAYER_HP, dmg, arm, boss), [NAMES[i] for i in items if i in NAMES]])
rows.sort(key=lambda r: r[0])
wins, losses = [r for r in rows if r[3]], [r for r in rows if not r[3]]
data = {"input": {"boss": list(boss), "hp": PLAYER_HP, "rows": rows, "answers": [wins[0][0], losses[-1][0]],
                  "best": wins[0], "worst": losses[-1]}}
assert data["input"]["answers"] == [121, 201] and len(rows) == 660
# The example fight from the puzzle, for the page to replay: 8 hp, 5 damage, 5 armour against 12, 7, 2.
data["example"] = {"fight": [8, 5, 5, 12, 7, 2], "wins": player_wins(8, 5, 5, (12, 7, 2))}
assert data["example"]["wins"]
write(data)
