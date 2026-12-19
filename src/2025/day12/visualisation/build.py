"""Build tree-farm.html: run ../day12.py on the example and on the real input, and inject into
template.html:
  - for every real region, the numbers behind the two bounds (cells needed vs area, presents
    vs 3x3 blocks), which settle all of them;
  - for the example regions, which the bounds can't settle, a traced copy of day12.py's search:
    about SNAPSHOTS evenly spaced snapshots of its state (presents placed, cells left empty),
    plus the packing it finds or, when there is none, the fullest it got.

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
SCRIPT = os.path.join(DAY_DIR, "day12.py")
SNAPSHOTS = 1200  # snapshots kept per region for Play (between this and twice this many)


def solve(input_path):
    """Run day12.py on input_path (it reads input.txt from the current directory)."""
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
    return ns, int(printed["Part 1"])


def traced_search(ns, w, h, counts):
    """day12.py's search (steps 4-7), recording what it does. Returns
    (fits, snapshots, events in all, placements of the packing or of the fullest partial one).
    An event is a present placed or taken back, or a cell left empty or reopened."""
    ORIENTATIONS, SIZE = ns["ORIENTATIONS"], ns["SIZE"]
    need = sum(n * s for n, s in zip(counts, SIZE))
    placements = [[] for _ in range(w * h)]
    for s, options in enumerate(ORIENTATIONS):
        for cells in options:
            for y in range(h):
                for x in range(w):
                    spots = [(y + dy, x + dx) for dy, dx in cells]
                    if all(0 <= yy < h and 0 <= xx < w for yy, xx in spots):
                        placements[y * w + x].append((s, sum(1 << (yy * w + xx) for yy, xx in spots)))
    full = (1 << (w * h)) - 1
    counts = counts[:]
    dead = set()
    stack, empty, best = [], [], []
    snaps, n_events, stride = [], [0], [1]

    def log():
        # Keep a snapshot every `stride` events; when there are too many, drop every other
        # one and double the stride, so they stay evenly spaced whatever the total.
        n_events[0] += 1
        if n_events[0] % stride[0] == 0:
            snaps.append({"n": n_events[0], "p": [list(p) for p in stack], "x": empty[:]})
            if len(snaps) >= 2 * SNAPSHOTS:
                snaps[:] = snaps[1::2]
                stride[0] *= 2

    def cells_of(m):
        return [i for i in range(w * h) if m >> i & 1]

    def search(filled, slack):
        if not any(counts):
            return True
        if filled == full:
            return False
        pos = (~filled & (filled + 1)).bit_length() - 1
        key = (filled >> pos, pos, slack, tuple(counts))
        if key in dead:
            return False
        for s, m in placements[pos]:
            if counts[s] and not filled & m:
                counts[s] -= 1
                stack.append([s, cells_of(m)])
                log()
                if len(stack) > len(best):
                    best[:] = [list(p) for p in stack]
                ok = search(filled | m, slack)
                if ok:
                    return True
                stack.pop()
                log()
                counts[s] += 1
        if slack:
            empty.append(pos)
            log()
            if search(filled | 1 << pos, slack - 1):
                return True
            empty.pop()
            log()
        dead.add(key)
        return False

    ok = search(0, w * h - need)
    snaps.append({"n": n_events[0], "p": [list(p) for p in (stack if ok else [])], "x": empty[:] if ok else []})
    return ok, snaps, n_events[0], stack if ok else best


def dataset(name, input_path):
    ns, answer = solve(input_path)
    shapes, regions, fits, SIZE = ns["shapes"], ns["regions"], ns["fits"], ns["SIZE"]
    out = []
    for w, h, counts in regions:
        need = sum(n * s for n, s in zip(counts, SIZE))
        blocks = (w // 3) * (h // 3)
        verdict = fits(w, h, counts)
        r = {"w": w, "h": h, "counts": counts, "need": need, "blocks": blocks, "fits": verdict}
        if need > w * h:
            r["why"] = "small"
            assert not verdict
        elif sum(counts) <= blocks:
            r["why"] = "blocks"
            assert verdict
        else:
            r["why"] = "search"
            ok, snaps, total, packing = traced_search(ns, w, h, counts)
            assert ok == verdict
            r.update(snaps=snaps, events=total, packing=packing)
        out.append(r)
    assert sum(r["fits"] for r in out) == answer
    kinds = {k: sum(r["why"] == k for r in out) for k in ("blocks", "small", "search")}
    print(f"{name}: {len(out)} regions, {answer} fit; settled by 3x3 blocks {kinds['blocks']}, "
          f"too small {kinds['small']}, needed the search {kinds['search']}"
          + "".join(f"; search {r['w']}x{r['h']}: {r['events']:,} events" for r in out if r["why"] == "search"))
    return {"name": name, "shapes": shapes, "size": SIZE, "regions": out, "answer": answer}


data = {
    "example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
    "input": dataset("input", os.path.join(DAY_DIR, "input.txt")),
}

with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
    html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "tree-farm.html")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
print("wrote", out, f"({os.path.getsize(out):,} bytes)")
