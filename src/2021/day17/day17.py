import fileinput
import re

# "target area: x=20..30, y=-10..-5"
x1, x2, y1, y2 = map(int, re.findall(r"-?\d+", "".join(fileinput.input("input.txt"))))
assert 0 < x1 <= x2 and y1 <= y2 < 0, "the reasoning below assumes the target is ahead and below"

# Part 1: find the highest point any trajectory reaches while still ending
# up inside the target area after some step.
#
# 1. The two directions don't interact: x only ever depends on the x
#    velocity (slowed by drag until it stops), y only on the y velocity
#    (pulled down by gravity). So the height of a trajectory comes only from
#    its starting y velocity vy, and it peaks at vy + (vy - 1) + ... + 1 =
#    vy (vy + 1) / 2.
# 2. Going up, a probe fired with vy > 0 passes y = 0, ..., peak; coming
#    down it hits exactly the same heights in reverse, so it is back at
#    y = 0 with velocity -(vy + 1). Its next step lands at -(vy + 1).
# 3. So if vy + 1 > -y1 (the target's bottom) it jumps straight from y = 0 to
#    below the target and misses. The largest vy that can work is
#    vy = -y1 - 1, landing exactly on the bottom row, and its peak is
#    (-y1 - 1)(-y1) / 2.
# 4. That needs an x velocity that is inside x1..x2 at that late step. A
#    probe fired with vx stops after vx steps at x = vx (vx + 1) / 2 and then
#    hangs there, so any vx whose stopping point is in x1..x2 will do.
# 5. Rather than trust the formula alone, the script searches every
#    trajectory, which part 2 is likely to need anyway, and checks the two
#    agree. The search only needs vx in 1..x2 (faster overshoots on step 1)
#    and vy in y1..-y1-1 (lower undershoots on step 1; higher misses, step 3).


def hits(vx, vy):
    """Simulate a launch; return the peak height if it ever lands in the target, else None."""
    x = y = peak = 0
    while x <= x2 and y >= y1:  # past either edge, it can never come back
        x, y = x + vx, y + vy
        vx, vy = vx - (vx > 0), vy - 1
        peak = max(peak, y)
        if x1 <= x <= x2 and y1 <= y <= y2:
            return peak
    return None


hits_found = {(vx, vy): peak for vx in range(1, x2 + 1) for vy in range(y1, -y1)
              if (peak := hits(vx, vy)) is not None}  # step 5

best = max(hits_found.values())
assert any(x1 <= vx * (vx + 1) // 2 <= x2 for vx in range(1, x2 + 1))  # step 4
assert best == (-y1 - 1) * -y1 // 2  # step 3
print("Part 1:", best)

# Part 2: count every initial velocity that lands in the target.
#
# 6. The search in step 5 already tried every velocity that could possibly
#    work, and kept each one that hits, so the answer is just how many it
#    kept. The ranges are complete, not a guess: any vx above x2 or vy below
#    y1 is past the target after the first step, and any vy above -y1 - 1
#    jumps over it on the way down (step 3).
# 7. About 67 x 520 = 35,000 launches, each simulated until it lands or
#    passes the target, is quick.

print("Part 2:", len(hits_found))
