import re
from fractions import Fraction
from itertools import combinations

INPUT_FILE = 'input.txt'
AREA = (200000000000000, 400000000000000)

# Each hailstone is a position p and a velocity v; at time t it is at p + t*v.
# Everything is done in exact arithmetic (integers and Fractions): the
# positions are around 10^14, too big for floats to be trusted.
#
# 1. Part 1, in x and y only. Two paths p1 + s*v1 and p2 + t*v2 meet where
#        s*v1 - t*v2 = p2 - p1,
#    two linear equations in s and t. Cramer's rule solves them, and there is
#    no crossing if the determinant is 0 (parallel paths). A crossing counts
#    if s >= 0 and t >= 0 (it is in both stones' futures, not their pasts)
#    and it lies inside the test area.
#
# 2. Part 2: a rock thrown from P with velocity V hits every stone i at some
#    time t_i:  P + t_i*V = p_i + t_i*v_i,  so  P - p_i = t_i*(v_i - V).
#    The vectors P - p_i and V - v_i point the same way, so their cross
#    product is zero:  (P - p_i) x (V - v_i) = 0.
#    Expanded, that is  P x V - P x v_i - p_i x V + p_i x v_i = 0. The only
#    nonlinear part, P x V, is the same for every stone. So subtracting the
#    equations for two stones cancels it and leaves three equations linear in
#    the six unknowns (Px, Py, Pz, Vx, Vy, Vz).
#
# 3. Stones 0 and 1 give three equations and stones 0 and 2 three more: six
#    linear equations in six unknowns. Gauss-Jordan elimination with Fractions
#    solves them exactly. The answer is Px + Py + Pz.


def read(fname):
    return [tuple(map(int, re.findall(r"-?\d+", l))) for l in open(fname) if l.strip()]


def crossing(a, b):  # step 1
    x1, y1, _, vx1, vy1, _ = a
    x2, y2, _, vx2, vy2, _ = b
    det = vx1 * -vy2 - vy1 * -vx2
    if det == 0:
        return None
    s = Fraction((x2 - x1) * -vy2 - (y2 - y1) * -vx2, det)
    t = Fraction(vx1 * (y2 - y1) - vy1 * (x2 - x1), det)
    return s, t, x1 + s * vx1, y1 + s * vy1


def part1(stones, lo, hi):
    count = 0
    for a, b in combinations(stones, 2):
        c = crossing(a, b)
        if c and c[0] >= 0 and c[1] >= 0 and lo <= c[2] <= hi and lo <= c[3] <= hi:
            count += 1
    return count


def cross_rows(a, b):
    """Step 2: the two stones' cross-product equations, subtracted: 3 rows over (Px, Py, Pz, Vx, Vy, Vz, constant)."""
    def rows(x, y, z, u, v, w):
        # the parts of  - P x v - p x V + p x v  for this stone (P x V cancels)
        return [
            ([0, -w, v, 0, z, -y], y * w - z * v),
            ([w, 0, -u, -z, 0, x], z * u - x * w),
            ([-v, u, 0, y, -x, 0], x * v - y * u),
        ]
    out = []
    for (ca, ka), (cb, kb) in zip(rows(*a), rows(*b)):
        out.append([p - q for p, q in zip(ca, cb)] + [kb - ka])
    return out


def solve_linear(rows):
    """Gauss-Jordan elimination on an augmented matrix, in Fractions."""
    m = [[Fraction(v) for v in r] for r in rows]
    n = len(m)
    for col in range(n):
        piv = next(r for r in range(col, n) if m[r][col] != 0)
        m[col], m[piv] = m[piv], m[col]
        m[col] = [v / m[col][col] for v in m[col]]
        for r in range(n):
            if r != col and m[r][col] != 0:
                f = m[r][col]
                m[r] = [a - f * b for a, b in zip(m[r], m[col])]
    return [r[-1] for r in m]


def rock(stones):  # step 3
    P = solve_linear(cross_rows(stones[0], stones[1]) + cross_rows(stones[0], stones[2]))
    assert all(v.denominator == 1 for v in P)
    return [int(v) for v in P]


def part2(stones):
    return sum(rock(stones)[:3])


if __name__ == '__main__':
    example = read('test.txt')
    assert part1(example, 7, 27) == 2 and part2(example) == 47
    assert rock(example) == [24, 13, 10, -3, 1, 2]

    stones = read(INPUT_FILE)
    print(f"Part 1: {part1(stones, *AREA)}")
    print(f"Part 2: {part2(stones)}")
