import fileinput
import re

# Each line is "acc = acc + X" or "acc = X - acc", optionally followed by
# "if acc < Y" or "if acc > Y". X and Y may be negative.
LINE = re.compile(r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?")

program = []
for line in fileinput.input("input.txt"):
    line = line.strip()
    if not line:
        continue
    match = LINE.fullmatch(line)
    if not match:
        raise ValueError(f"can't parse: {line!r}")
    add, sub, op, y = match.groups()
    # Each instruction becomes (kind, X, op, Y): kind "+" for acc + X, "-" for X - acc.
    program.append(("+", int(add), op, int(y) if y else None) if add is not None
                   else ("-", int(sub), op, int(y) if y else None))

TARGET = 2026


# Part 1: run the program
#
# 1. Start with acc = 2026 and run every line once, top to bottom. There are no
#    jumps or loops.
# 2. A line with a guard is skipped when the guard is false.
# 3. Python integers are exact at any size, so the input's ~1e14 constants are
#    no problem. Example: 2026 -> 3545.
def run(acc):
    for kind, x, op, y in program:
        if op == "<" and not acc < y or op == ">" and not acc > y:
            continue
        acc = acc + x if kind == "+" else x - acc
    return acc


print("Part 1:", run(TARGET))


# Part 2: count every location ID that the program maps to 2026
#
# 1. The input is now the unknown: any integer, including negatives. The
#    constants are around 1e14, so trying values one by one is hopeless.
#
# 2. The shape of the program. Each instruction is x -> x + X (a shift) or
#    x -> X - x (a reflection about X/2), and a guard cuts the number line at Y.
#    So the whole program is a piecewise function whose pieces all have slope +1
#    or -1, cut at the guard values.
#
# 3. Why running forwards fails. Push the whole number line through, splitting
#    a piece wherever a guard cuts it; each piece is acc = +-x + b, so it holds
#    at most one solution. That works on the example (48 pieces, 40 solutions)
#    but not on the input. Every guarded reflection folds one stretch of the
#    line over another, and later guards must cut every overlapping copy
#    separately. The pieces roughly double at each fold and can't be merged,
#    because each carries its own formula. It ran for minutes without finishing.
#
# 4. Run backwards instead, refining a set of constraints. Keep T, the set of
#    values that, at this point in the program, will end at 2026. Start with
#    T = {2026} after the last line and step back one line at a time. For a line
#    "if guard G then apply h", a value ends up in T in one of two ways:
#        - G holds and h(value) is in T:   h^-1(T) inside G
#        - G fails and the value is in T:   T outside G
#    so  T_before = (h^-1(T) & G) | (T - G).  An unguarded line is just h^-1(T).
#
#    Undoing an instruction:
#        - acc + X undoes to v - X:    [a, b] -> [a - X, b - X]
#        - X - acc is its own inverse: [a, b] -> [X - b, X - a] (the ends swap)
#    A guard is a half-line, so each step is shifting, flipping, clipping and
#    merging intervals. Example trace, reading upwards from the last line:
#        after line 12:  2026
#        before line 12: 2385                  (acc + -359: just shifts)
#        before line 11: 2384..2385            (fired from 2384, or skipped at 2385)
#        before line 7:  2380, 2383..2384, 2389..2390, 2393   (the folds split it)
#        before line 1:  the 40 IDs from 412 to 507
#
# 5. Why backwards stays small. T is only a set of values: every interval in it
#    means the same thing, "these values work". So overlapping or touching
#    intervals merge back into one. That's exactly what forwards couldn't do.
#    The real input peaks at 107,808 intervals and runs in well under a second.
#
# 6. Once every line is undone, T is exactly the set of location IDs that give
#    2026, and the answer is the total size of its intervals. Example: 40.
#    Each piece of a slope +-1 function has at most one solution, so the answer
#    is finite. INF stands in for infinity: it is far beyond anything 183
#    constants of ~1e14 can reach, and the final check confirms no interval got
#    near it.
#
# (The portion library does the same with real infinities, merging and set
# operators: T = (pre & G) | (T - G) on its discrete-integer intervals. It gives
# the same answer but takes ~12 s and its discrete API is marked experimental,
# so this is written by hand.)
INF = 10 ** 40


def clip(intervals, lo, hi):
    """The parts of intervals inside [lo, hi]."""
    return [(max(a, lo), min(b, hi)) for a, b in intervals if max(a, lo) <= min(b, hi)]


def merge(intervals):
    """Sort, and join intervals that overlap or touch (they're integers, so [1,2] + [3,4] = [1,4])."""
    intervals.sort()
    out = []
    for a, b in intervals:
        if out and a <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


targets = [(TARGET, TARGET)]
for kind, x, op, y in reversed(program):
    # Step 4: undo the instruction on every interval.
    if kind == "+":
        undone = [(a - x, b - x) for a, b in targets]
    else:
        undone = [(x - b, x - a) for a, b in targets]
    if op is None:
        targets = merge(undone)
        continue
    # The guard G as a closed integer range, and the range where it fails.
    if op == "<":
        guard, fails = (-INF, y - 1), (y, INF)
    else:
        guard, fails = (y + 1, INF), (-INF, y)
    targets = merge(clip(undone, *guard) + clip(targets, *fails))

if any(abs(a) >= INF // 10 or abs(b) >= INF // 10 for a, b in targets):
    raise ValueError("an interval reached INF: the answer may be infinite")  # step 6
print("Part 2:", sum(b - a + 1 for a, b in targets))
