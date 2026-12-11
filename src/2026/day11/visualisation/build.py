"""Build intervals.html: run ../day11.py, replay its backward pass keeping the set of values
before every line, and inject a picture of each set into template.html.

The sets get large (107,808 intervals before line 1), so each one goes in as a row of BINS
coverage values: how much of each bin is in the set, 0-255. Two versions:
  - "own": each row scaled to its own lowest..highest value, to show its shape;
  - "shared": every row on one symmetric-log axis, to show how far the values spread.
For the top row (the location IDs, which are the part 2 answer) it also stores one real ID per
bin, so the page can run it forwards and show it landing on 2026.

Run from anywhere:  python build.py
"""
import base64
import bisect
import contextlib
import io
import json
import math
import os
import runpy

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
BINS = 600

os.chdir(DAY_DIR)  # day11.py reads input.txt from the current directory
with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path("day11.py")
program, clip, merge, INF, TARGET, run = (ns[k] for k in ("program", "clip", "merge", "INF", "TARGET", "run"))

with open("input.txt") as f:
    lines = [line.strip() for line in f if line.strip()]
assert len(lines) == len(program)

# The backward pass, exactly as day11.py does it, keeping every step.
# rows[i] is the set before line i+1 (0-based: before program[i]); rows[-1] is {2026}.
rows = [[(TARGET, TARGET)]]
split = []  # for each line, bottom up: (size that ran the line, size that skipped it)
for kind, x, op, y in reversed(program):
    targets = rows[-1]
    undone = [(a - x, b - x) for a, b in targets] if kind == "+" else [(x - b, x - a) for a, b in targets]
    if op is None:
        rows.append(merge(undone))
        split.append((sum(b - a + 1 for a, b in undone), 0))
        continue
    guard, fails = ((-INF, y - 1), (y, INF)) if op == "<" else ((y + 1, INF), (-INF, y))
    fired, skipped = clip(undone, *guard), clip(targets, *fails)
    rows.append(merge(fired + skipped))
    split.append((sum(b - a + 1 for a, b in fired), sum(b - a + 1 for a, b in skipped)))
rows.reverse()
split.reverse()
assert rows[0] == ns["targets"], "replay disagrees with day11.py"

# Part 1's path: acc before each line, starting from 2026.
path, acc = [TARGET], TARGET
for kind, x, op, y in program:
    if not (op == "<" and not acc < y or op == ">" and not acc > y):
        acc = acc + x if kind == "+" else x - acc
    path.append(acc)
assert path[-1] == run(TARGET)

# Symmetric log: sign(v) * log10(1 + |v|), so 0 sits in the middle and every power of ten
# gets the same width on both sides.
def slog(v):
    return math.copysign(math.log10(1 + abs(v)), v)


def unslog(t):
    return math.copysign(10 ** abs(t) - 1, t)


reach = max(max(abs(r[0][0]), abs(r[-1][1])) for r in rows)
reach = max(reach, max(abs(v) for v in path))
TMAX = math.ceil(slog(reach) * 10) / 10


def coverage(intervals, edges):
    """Fraction of each bin [edges[j], edges[j+1]) covered by the intervals, as bytes 0-255
    (anything covered at all gets at least 1, so a single ID still shows)."""
    cover = [0.0] * BINS
    for a, b in intervals:
        lo, hi = a, b + 1  # the integers a..b as the real range [a, b+1)
        j = max(0, bisect.bisect_right(edges, lo) - 1)
        while j < BINS and edges[j] < hi:
            overlap = min(hi, edges[j + 1]) - max(lo, edges[j])
            if overlap > 0:
                cover[j] += overlap / (edges[j + 1] - edges[j])
            j += 1
    return bytes(0 if c <= 0 else max(1, min(255, round(c * 255))) for c in cover)


def own_edges(row):
    lo, hi = row[0][0], row[-1][1] + 1
    return [lo + (hi - lo) * j / BINS for j in range(BINS + 1)]


shared_edges = [unslog(-TMAX + 2 * TMAX * j / BINS) for j in range(BINS + 1)]


def samples(row, edges):
    """One real member of the set per bin (None for an empty bin)."""
    starts = [a for a, _ in row]
    out = []
    for j in range(BINS):
        lo, hi = math.ceil(edges[j]), edges[j + 1]
        k = max(0, bisect.bisect_right(starts, lo) - 1)
        while k < len(row) and row[k][1] < lo:
            k += 1
        out.append(str(max(row[k][0], lo)) if k < len(row) and max(row[k][0], lo) < hi else None)
    return out


own = b"".join(coverage(r, own_edges(r)) for r in rows)
shared = b"".join(coverage(r, shared_edges) for r in rows)
answer = sum(b - a + 1 for a, b in rows[0])

data = {
    "bins": BINS,
    "tmax": TMAX,
    "lines": lines,
    # Per line: [kind, X, op, Y], numbers as strings because JavaScript numbers aren't exact
    # past 2**53 (the page runs IDs forwards with BigInt).
    "program": [[k, str(x), op, None if y is None else str(y)] for k, x, op, y in program],
    "rows": [{"lo": str(r[0][0]), "hi": str(r[-1][1]), "n": len(r), "size": str(sum(b - a + 1 for a, b in r))} for r in rows],
    "split": [[str(f), str(s)] for f, s in split],
    "path": [str(v) for v in path],
    "own": base64.b64encode(own).decode(),
    "shared": base64.b64encode(shared).decode(),
    "samplesOwn": samples(rows[0], own_edges(rows[0])),
    "samplesShared": samples(rows[0], shared_edges),
    "answers": [str(path[-1]), str(answer)],
}

# Every sampled ID must really map to 2026.
for s in data["samplesOwn"] + data["samplesShared"]:
    assert s is None or run(int(s)) == TARGET, s

with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
    html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
with open(os.path.join(HERE, "intervals.html"), "w", encoding="utf-8", newline="\n") as f:
    f.write(html)

single = next(i for i, r in enumerate(rows) if all(len(q) == 1 for q in rows[i:]))
print(f"{len(program)} lines; the set is a single interval from line {single + 1} down; "
      f"{len(rows[0]):,} intervals before line 1, {answer:,} IDs")
print(f"part 1 path: 2026 -> {path[-1]:,}; shared axis +-10^{TMAX}")
print("wrote", os.path.join(HERE, "intervals.html"), f"({os.path.getsize(os.path.join(HERE, 'intervals.html')):,} bytes)")
