import fileinput
from functools import lru_cache
from fractions import Fraction
from itertools import combinations, product
from math import inf, lcm

# One machine per line: [lights] (button) (button) ... {joltages}.
machines = []
for line in fileinput.input("input.txt"):
    if not line.strip():
        continue
    lights, *buttons, joltage = line.split()
    machines.append((
        lights[1:-1],
        [tuple(map(int, b[1:-1].split(","))) for b in buttons],
        tuple(map(int, joltage[1:-1].split(","))),
    ))

# Part 1: all lights start off. Each button toggles some lights. Find the
# fewest presses that make the lights match the diagram, summed over all
# machines.
#
# 1. Pressing a button twice toggles the same lights twice, which changes
#    nothing. So in a shortest answer every button is pressed 0 or 1 times,
#    and the question is just which buttons to press.
# 2. The order of presses doesn't matter either: each light ends up on if an
#    odd number of the pressed buttons touch it.
# 3. Write the lights as bits of an integer (light i is bit i). A button is
#    then a mask, and pressing it is XOR. A set of presses gives the XOR of
#    its masks.
# 4. Try sets of buttons by size, 0 first, then 1, 2, ...; the first size
#    with a set whose XOR equals the target is the answer for that machine.
#    With at most 13 buttons there are at most 2^13 = 8192 sets, so this is
#    instant. (The same thing as a graph: light states are nodes, buttons
#    are edges, and the answer is a shortest path from "all off", which
#    networkx's shortest_path_length would also find.)
# 5. A solution always exists in the puzzle, so the loop always returns.


def mask(lights):
    return sum(1 << i for i in lights)  # step 3


def fewest_presses(lights, buttons):
    target = mask(i for i, ch in enumerate(lights) if ch == "#")
    masks = [mask(b) for b in buttons]
    for size in range(len(masks) + 1):  # step 4
        for pressed in combinations(masks, size):
            state = 0
            for m in pressed:
                state ^= m
            if state == target:
                return size
    raise ValueError("no way to match " + lights)  # step 5


print("Part 1:", sum(fewest_presses(lights, buttons) for lights, buttons, _ in machines))

# Part 2: now each button adds 1 to each of its counters, and the counters
# must reach the joltages exactly. Fewest presses in total, summed over all
# machines.
#
# 1. This is an integer linear programme: find whole press counts x >= 0
#    with A x = b (A[i][j] = 1 if button j adds to counter i) and sum(x) as
#    small as possible. A solver such as scipy's milp or z3 would do it, but
#    there is a neat way that reuses part 1, with only the standard library.
# 2. Split every press count into its last bit and the rest:
#    x = p + 2y, where p = x mod 2 is 0 or 1 for each button. Pressing the
#    buttons in p once each adds A p to the counters; the rest, 2y, must add
#    the remaining b - A p.
# 3. 2y adds an even amount to every counter. So A p must have the same
#    parity as b on every counter: exactly a part 1 problem, with lights "on"
#    where the joltage is odd. And b - A p must not go negative.
# 4. Then A y = (b - A p) / 2: the same problem with every target halved. So
#        fewest(b) = min over valid p of |p| + 2 * fewest((b - A p) / 2),
#    and fewest(0, 0, ...) = 0. Every answer x is reached this way (take
#    p = x mod 2, y = x // 2), so trying every valid p finds the true minimum.
# 5. It is fast because the targets halve each level: joltages up to about
#    300 need about 9 levels, and lru_cache stops repeated sub-problems being
#    solved twice. Each level tries at most 2^13 sets p, grouped in advance by
#    the parity pattern they produce so only the matching ones are looked at.
# 6. If no p works, that branch has no answer; inf keeps it out of the min.


def halving_presses(buttons, joltage):
    """Press counts for each button, found by halving (steps 2-6)."""
    n = len(joltage)
    # Step 5: every set p of buttons pressed once, as (button indices,
    # counter increases), grouped by which counters it makes odd.
    by_parity = {}
    for size in range(len(buttons) + 1):
        for pressed in combinations(range(len(buttons)), size):
            add = [0] * n
            for j in pressed:
                for i in buttons[j]:
                    add[i] += 1
            by_parity.setdefault(mask(i for i in range(n) if add[i] % 2), []).append((pressed, add))

    @lru_cache(maxsize=None)
    def fewest(target):
        """(fewest presses, the set p pressed once at this level)."""
        if not any(target):
            return 0, ()
        best = inf, None  # step 6
        parity = mask(i for i in range(n) if target[i] % 2)
        for pressed, add in by_parity.get(parity, []):  # step 3
            if all(a <= t for a, t in zip(add, target)):
                half = tuple((t - a) // 2 for t, a in zip(target, add))
                cost = len(pressed) + 2 * fewest(half)[0]  # step 4
                if cost < best[0]:
                    best = cost, pressed
        return best

    # Step 7: walk back down the levels. A button in p at level k (counting
    # from 0) was pressed 2^k times there, so its press count's binary digits
    # are exactly which levels it was in.
    presses, target, k = [0] * len(buttons), tuple(joltage), 0
    while any(target):
        pressed = fewest(target)[1]
        for j in pressed:
            presses[j] += 1 << k
        target = tuple((t - sum(1 for j in pressed if i in buttons[j])) // 2 for i, t in enumerate(target))
        k += 1
    return presses


# 7. To report the presses rather than only their number, keep the p chosen
#    at each level. Button j's press count is then the sum of 2^k over the
#    levels k whose p contains j: the levels are its press count in binary.
#
# Check: Gaussian elimination. A x = b is a linear system, so solve it the
# school way, then deal with what elimination can't: whole numbers, nothing
# negative, fewest presses.
#
# A. Row-reduce [A | b] over the rationals (Fraction keeps it exact) to
#    reduced row echelon form: each pivot column has a single 1 and zeros
#    elsewhere. A row 0 = c with c != 0 would mean no solution at all.
# B. There are often more buttons than independent counters, so some
#    columns get no pivot. Those buttons are free variables: any values for
#    them give exactly one value for every pivot button, from its row:
#    x_pivot = rhs - sum(coefficient * x_free).
# C. In the real input 107 machines have no free variable (one solution),
#    47 have 1, 39 have 2 and 7 have 3.
# D. Each free button can't be pressed more often than the smallest target
#    among the counters it adds to. Try every combination of free values in
#    those ranges (about 2 million over all machines), work out the pivot
#    buttons, and keep the cheapest combination where they all come out as
#    whole numbers >= 0.
# E. To keep the inner loop in integers, scale each row by the lowest common
#    denominator d of its fractions: d * x_pivot = R - sum(a * x_free), and
#    the value is valid only if that is >= 0 and divisible by d.


def row_reduce(buttons, joltage):
    """Step A: reduced row echelon form of [A | b], its pivot columns, and its free columns."""
    m = len(buttons)
    rows = [[Fraction(int(i in b)) for b in buttons] + [Fraction(t)] for i, t in enumerate(joltage)]
    pivots, r = [], 0
    for c in range(m):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None:
            continue  # step B: a free column
        rows[r], rows[p] = rows[p], rows[r]
        rows[r] = [v / rows[r][c] for v in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                f = rows[i][c]
                rows[i] = [v - f * w for v, w in zip(rows[i], rows[r])]
        pivots.append(c)
        r += 1
    assert not any(row[-1] for row in rows[r:]), "no solution"  # step A
    free = [c for c in range(m) if c not in pivots]
    return rows[:r], pivots, free


def elimination_presses(buttons, joltage):
    """Press counts for each button, by elimination and a search of the free variables (steps A-E)."""
    rows, pivots, free = row_reduce(buttons, joltage)
    scaled = []  # step E: (d, R, [a for each free column]) per pivot row
    for row in rows:
        d = lcm(*(v.denominator for v in row))
        scaled.append((d, int(row[-1] * d), [int(row[f] * d) for f in free]))
    bounds = [min(joltage[i] for i in buttons[f]) for f in free]  # step D
    best, best_presses = inf, None
    for values in product(*(range(b + 1) for b in bounds)):
        pivot_values = []
        for d, R, coeffs in scaled:
            v = R - sum(a * x for a, x in zip(coeffs, values))
            if v < 0 or v % d:
                break
            pivot_values.append(v // d)
        else:
            total = sum(values) + sum(pivot_values)
            if total < best:
                best = total
                best_presses = [0] * len(buttons)
                for c, v in zip(pivots + free, pivot_values + list(values)):
                    best_presses[c] = v
    return best_presses


def check(presses, buttons, joltage):
    assert all(x >= 0 for x in presses)
    assert [sum(x for x, b in zip(presses, buttons) if i in b) for i in range(len(joltage))] == list(joltage)
    return sum(presses)


halving = [check(halving_presses(b, j), b, j) for _, b, j in machines]
elimination = [check(elimination_presses(b, j), b, j) for _, b, j in machines]
assert halving == elimination, "halving and elimination disagree"
print("Part 2:", sum(halving))
