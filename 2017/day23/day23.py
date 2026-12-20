import fileinput

import sympy

program = [line.split() for line in fileinput.input("input.txt") if line.strip()]

# Part 1: how many times is mul run (with a = 0)?
#
# 1. Run the machine (set, sub, mul, jnz) and count the muls.
#
# Part 2: the value left in h with a = 1.
#
# 2. With a = 1 the program sets up b and c, then for every b from b to c in
#    steps of 17 it tries every pair d, e < b to see whether d * e = b,
#    setting f = 0 if so, and adds 1 to h when f was cleared: h counts the
#    composite numbers among b, b + 17, ..., c. Doing that by running the
#    program would take forever.
# 3. So run only the setup (up to the first "set f 1") to get b and c, read
#    the step from the "sub b -17" line, and count with sympy.isprime.


def run(a, stop_at=None):
    reg = dict.fromkeys("abcdefgh", 0)
    reg["a"] = a
    val = lambda x: reg[x] if x in reg else int(x)
    pc = muls = 0
    while 0 <= pc < len(program) and pc != stop_at:
        op, x, y = program[pc]
        if op == "set":
            reg[x] = val(y)
        elif op == "sub":
            reg[x] -= val(y)
        elif op == "mul":
            reg[x] *= val(y)
            muls += 1
        elif op == "jnz" and val(x):
            pc += val(y)
            continue
        pc += 1
    return reg, muls


print("Part 1:", run(0)[1])

loop_start = program.index(["set", "f", "1"])  # step 3
reg, _ = run(1, stop_at=loop_start)
step = -int(next(y for op, x, y in program[loop_start:] if op == "sub" and x == "b"))
print("Part 2:", sum(not sympy.isprime(n) for n in range(reg["b"], reg["c"] + 1, step)))
