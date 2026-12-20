import fileinput

lines = [line.strip() for line in fileinput.input(files="input.txt") if line.strip()]

# Each line is a direction (L or R) followed by a distance in clicks.
# L moves toward lower numbers, R toward higher, so L is a negative step.
rotations = [(-1 if line[0] == "L" else 1) * int(line[1:]) for line in lines]

# Part 1: count how often the dial is left pointing at 0 after a rotation.
#
# 1. The dial has 100 positions, 0..99, and wraps both ways, so a position is
#    just a number mod 100. Python's % always gives a result in 0..99, even
#    for negatives (-18 % 100 == 82), so L and R are handled the same way.
# 2. Start at 50, apply each rotation, and reduce mod 100.
# 3. Only the position at the end of each rotation counts; passing through 0
#    in the middle of a long turn (e.g. L68 from 50) does not.
position = 50
zeros = 0
for step in rotations:
    position = (position + step) % 100  # step 2
    if position == 0:  # step 3
        zeros += 1

print("Part 1:", zeros)

# Part 2: count every click that leaves the dial on 0, during a rotation as
# well as at its end.
#
# 1. Stop wrapping. Track an unbounded position p (50, then e.g. -18 rather
#    than 82). The dial shows p % 100, so it is on 0 exactly when p is a
#    multiple of 100. The question becomes: how many multiples of 100 does
#    each rotation step onto?
# 2. A rotation of R d visits p+1, ..., p+d: the interval (p, p+d]. The
#    number of multiples of 100 in (a, b] is b // 100 - a // 100.
# 3. A rotation of L d visits p-1, ..., p-d: the interval [p-d, p). That is
#    (p-d-1, p-1] for integers, so the count is (p-1) // 100 - (p-d-1) // 100.
#    Steps 2 and 3 differ because the start p is never counted (it was the
#    end of the previous rotation, so it was counted then) and the end is.
# 4. // is floor division, so it is correct for negative p too
#    (-1 // 100 == -1), which is why the unbounded position works.
# 5. This handles R1000 from 50 in one step (1050 // 100 - 50 // 100 == 10),
#    with no need to walk the clicks one at a time.
p = 50
clicks = 0
for step in rotations:
    if step > 0:
        clicks += (p + step) // 100 - p // 100  # step 2
    else:
        clicks += (p - 1) // 100 - (p + step - 1) // 100  # step 3
    p += step

print("Part 2:", clicks)
