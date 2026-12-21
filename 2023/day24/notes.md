---
algorithms: line-intersection, linear-algebra
puzzle: Hailstones each have a position and velocity in 3D. Part 1 counts the pairs whose paths cross, ignoring z, inside a test area; part 2 finds where to throw a rock so that it hits every hailstone, and sums its starting coordinates.
---

Everything is done in exact arithmetic, because the positions are around 10^14.

**Part 1:** in x and y only, two paths `p1 + s·v1` and `p2 + t·v2` meet where `s·v1 - t·v2 = p2 - p1`. Cramer's rule gives `s` and `t`, and parallel paths have no crossing. A crossing counts when both `s` and `t` are non-negative and it lies inside the test area.

**Part 2:** the rock, thrown from `P` with velocity `V`, hits stone `i` when `P - p_i = t_i (v_i - V)`. So `(P - p_i) × (V - v_i) = 0`. Expanded, the only nonlinear term, `P × V`, is the same for every stone. Subtracting the equations for two stones leaves three equations linear in `P` and `V`. Stones 0 and 1, and 0 and 2, give six equations in six unknowns, which Gauss-Jordan elimination over `Fraction`s solves exactly. The answer is `Px + Py + Pz`.
