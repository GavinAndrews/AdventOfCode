"""Build dirac-dice.html: run ../day21.py on the example and on the real input, and inject into
template.html two things for each:

- the practice game turn by turn (who moved, the three rolls, where they landed, the scores),
  checked against day21.py's part 1 answer;
- the Dirac game turn by turn, as a forward count: after each turn, how many universes are
  still playing at each pair of scores, and how many each player has won so far. The final
  win counts are checked against day21.py's memoised wins().

Run from anywhere:  python build.py
"""
import contextlib
import io
import json
import os
import runpy
import shutil
import tempfile
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
SCRIPT = os.path.join(DAY_DIR, "day21.py")


def solve(input_path):
    """Run day21.py on input_path (it reads input.txt from the current directory)."""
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


def practice(starts):
    """The same rules as practice_game(), recording each turn: [player, roll1, position, score]."""
    positions, scores, rolls, player, turns = list(starts), [0, 0], 0, 0, []
    while True:
        first = rolls % 100 + 1
        move = sum(n % 100 + 1 for n in range(rolls, rolls + 3))
        rolls += 3
        positions[player] = (positions[player] - 1 + move) % 10 + 1
        scores[player] += positions[player]
        turns.append([player, first, positions[player], scores[player]])
        if scores[player] >= 1000:
            return turns, scores[1 - player] * rolls, rolls
        player = 1 - player


def dirac(starts, totals):
    """Forward count, turn by turn: universes still playing by (score 1, score 2), and wins."""
    states = Counter({(starts[0], 0, starts[1], 0): 1})  # (pos1, score1, pos2, score2) -> universes
    won, turns, player = [0, 0], [], 0
    while states:
        nxt, finished = Counter(), 0
        for (p1, s1, p2, s2), n in states.items():
            for total, ways in totals.items():
                if player == 0:
                    p = (p1 - 1 + total) % 10 + 1
                    if s1 + p >= 21:
                        won[0] += n * ways
                        finished += n * ways
                    else:
                        nxt[(p, s1 + p, p2, s2)] += n * ways
                else:
                    p = (p2 - 1 + total) % 10 + 1
                    if s2 + p >= 21:
                        won[1] += n * ways
                        finished += n * ways
                    else:
                        nxt[(p1, s1, p, s2 + p)] += n * ways
        states = nxt
        grid = [[0] * 21 for _ in range(21)]  # grid[score 2][score 1]
        for (_, s1, _, s2), n in states.items():
            grid[s2][s1] += n
        turns.append({"player": player, "finished": finished, "won": list(won), "grid": grid,
                      "playing": sum(states.values()), "states": len(states)})
        player = 1 - player
    assert max(won) < 2 ** 53, "counts would lose precision in JavaScript"
    return turns, won


def dataset(name, input_path):
    ns, answers = solve(input_path)
    starts = ns["starts"]
    turns, product, rolls = practice(starts)
    assert product == answers[0]
    dturns, won = dirac(starts, ns["TOTALS"])
    assert tuple(won) == ns["wins"]((starts[0], 0), (starts[1], 0)) and max(won) == answers[1]
    print(f"{name}: starts {starts}; practice {len(turns)} turns, {rolls} rolls -> {product}; "
          f"Dirac {len(dturns)} turns, wins {won}, memo holds {ns['wins'].cache_info().currsize} situations")
    return {"name": name, "starts": starts, "practice": turns, "rolls": rolls, "dirac": dturns,
            "totals": sorted(ns["TOTALS"].items()), "memo": ns["wins"].cache_info().currsize, "answers": answers}


data = {"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
        "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))}

with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
    html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "dirac-dice.html")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
print("wrote", out, f"({os.path.getsize(out):,} bytes)")
