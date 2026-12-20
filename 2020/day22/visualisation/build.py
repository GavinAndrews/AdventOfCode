"""Build crab-combat.html for 2020 Day 22.

day22.py has no main (tests.py checks it), so this imports its parse(),
combat(), recursive_combat() and winner_score() and checks part_1() and
part_2() on the example (306 and 291) and on the real input (the answers in
tests.py and day22.txt). For the page it then replays both games with a
traced copy of recursive_combat:

1. Combat: both players draw their top card; the higher card wins, and the
   winner puts both at the bottom of their deck, their own first.
2. Recursive Combat: if a deck repeats an earlier round's (in this game),
   player 1 wins the game at once. If both players have at least as many
   cards left as the card they drew, the round is decided by a new sub-game
   played with copies of that many cards from each deck; otherwise the
   higher card wins as before.
3. The score is each card times its position from the bottom.

The page gets every round of the top-level game (both decks, who won and
why) and, for a round settled by a sub-game, the size of that sub-game.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
sys.path.insert(0, DAY_DIR)
import day22  # noqa: E402

sys.setrecursionlimit(10000)


def traced(decks, top):
    """recursive_combat (step 2), recording the top-level rounds. Returns
    (winner, decks, games, rounds): games and rounds count this game and
    every game inside it."""
    seen, rec, games, rounds = set(), [], 1, 0
    while True:
        if not decks[0] or not decks[1]:
            return (1 if not decks[1] else 2), decks, games, rounds, rec
        state = (tuple(decks[0]), tuple(decks[1]))
        if state in seen:
            if top:
                rec.append({"d": [list(decks[0]), list(decks[1])], "repeat": True})
            return 1, decks, games, rounds, rec
        seen.add(state)
        rounds += 1
        before = [list(decks[0]), list(decks[1])]
        p1, p2 = decks[0].pop(0), decks[1].pop(0)
        sub = None
        if len(decks[0]) >= p1 and len(decks[1]) >= p2:
            w, _, g, r, _ = traced([decks[0][:p1], decks[1][:p2]], False)
            games, rounds, sub = games + g, rounds + r, [g, r]
        else:
            w = 1 if p1 > p2 else 2
        decks[w - 1].extend((p1, p2) if w == 1 else (p2, p1))
        if top:
            rec.append({"d": before, "w": w, "sub": sub})


def plain(decks):
    """combat() (step 1), recording every round."""
    rec = []
    while decks[0] and decks[1]:
        before = [list(decks[0]), list(decks[1])]
        p1, p2 = decks[0].pop(0), decks[1].pop(0)
        w = 1 if p1 > p2 else 2
        decks[w - 1].extend((p1, p2) if w == 1 else (p2, p1))
        rec.append({"d": before, "w": w})
    return (1 if not decks[1] else 2), decks, rec


def dataset(path, expect):
    text = open(path).read()
    assert [day22.part_1(text), day22.part_2(text)] == expect, "day22.py disagrees"
    w1, d1, r1 = plain(day22.parse(text))
    w2, d2, games, rounds, r2 = traced(day22.parse(text), True)
    s1, s2 = day22.winner_score(w1, d1), day22.winner_score(w2, d2)  # step 3
    assert [s1, s2] == expect, ([s1, s2], expect)
    return {"p1": {"rounds": r1, "winner": w1, "final": d1}, "p2": {"rounds": r2, "winner": w2, "final": d2, "games": games, "allRounds": rounds},
            "answers": expect}


ex = dataset(os.path.join(DAY_DIR, "test.txt"), [306, 291])
inp = dataset(os.path.join(DAY_DIR, "input.txt"), [31308, 33647])
print("example", ex["answers"], ex["p2"]["games"], "games; input", inp["answers"], inp["p2"]["games"], "games", inp["p2"]["allRounds"], "rounds")
data = {"example": ex, "input": inp}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "crab-combat.html")
open(out, "w", encoding="utf-8", newline="\n").write(html)
print("wrote", out, f"({len(html):,} bytes)")
