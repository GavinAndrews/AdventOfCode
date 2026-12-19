import fileinput

program = [line.split() for line in fileinput.input("input.txt") if line.strip()]

# Part 1: the largest fourteen-digit model number (digits 1-9) that MONAD
# accepts, i.e. that leaves z = 0.
#
# 1. Trying numbers is hopeless (9^14 is 23 trillion), so read the program.
#    It is 14 blocks of 18 instructions, one per digit, all the same except
#    for three constants: block k does "div z D", "add x A" and "add y B".
#    Written out, a block with digit w does:
#        x = (z % 26) + A != w
#        z = z // D
#        if x: z = 26 * z + w + B
# 2. So z is a stack of base-26 "digits": 26 * z + v pushes v, z % 26 reads
#    the top, and z // 26 pops it.
# 3. When D is 1, A is always at least 10, so (z % 26) + A can never equal a
#    digit 1-9: x is 1 and the block always pushes w + B.
# 4. When D is 26 the block pops the top value t (pushed by some earlier
#    digit i as w_i + B_i), and pushes again unless w = t + A. There are 7
#    pushing blocks and 7 popping ones, so z ends at 0 only if no popping
#    block pushes back: every one must have w_j = w_i + B_i + A_j.
# 5. Pair each popping block j with the block i whose push it pops (a stack
#    walk over the blocks), giving 7 rules w_j = w_i + d, d = B_i + A_j. The
#    rules don't share digits, so each pair is chosen on its own: for the
#    largest number make the earlier digit as big as possible, w_i = 9 - d
#    if d >= 0 (then w_j = 9), else w_i = 9 (then w_j = 9 + d).
# 6. To be sure the reading is right, an ALU interpreter runs the real
#    program on the answer and must end with z = 0.

TEMPLATE = [line for line in program[:18]]
blocks = [program[i:i + 18] for i in range(0, len(program), 18)]
assert len(blocks) == 14
for block in blocks:  # step 1: the blocks really are alike apart from lines 4, 5 and 15
    for k, (mine, theirs) in enumerate(zip(block, TEMPLATE)):
        assert mine == theirs or k in (4, 5, 15), (k, mine)
D = [int(b[4][2]) for b in blocks]
A = [int(b[5][2]) for b in blocks]
B = [int(b[15][2]) for b in blocks]
assert all((d == 1) == (a >= 10) for d, a in zip(D, A))  # step 3


def pairs():  # step 5: (i, j, d) meaning digit j = digit i + d
    stack, out = [], []
    for j in range(14):
        if D[j] == 1:
            stack.append(j)
        else:
            i = stack.pop()
            out.append((i, j, B[i] + A[j]))
    assert not stack
    return out


def largest():
    digits = [0] * 14
    for i, j, d in pairs():
        digits[i] = 9 - d if d >= 0 else 9
        digits[j] = digits[i] + d
    return "".join(map(str, digits))


def run(program, digits):  # step 6
    """The ALU: run the program on the given digits and return z."""
    reg = dict.fromkeys("wxyz", 0)
    feed = iter(digits)
    for op, a, *rest in program:
        if op == "inp":
            reg[a] = int(next(feed))
            continue
        b = reg[rest[0]] if rest[0] in reg else int(rest[0])
        if op == "add":
            reg[a] += b
        elif op == "mul":
            reg[a] *= b
        elif op == "div":
            reg[a] = int(reg[a] / b)  # truncates toward zero
        elif op == "mod":
            reg[a] %= b
        elif op == "eql":
            reg[a] = int(reg[a] == b)
    return reg["z"]


answer = largest()
assert run(program, answer) == 0
print("Part 1:", answer)

# Part 2: the smallest accepted model number.
#
# 7. The same 7 rules, now making the earlier digit of each pair as small as
#    possible: w_i = 1 if d >= 0 (then w_j = 1 + d), else w_i = 1 - d (then
#    w_j = 1). Checked on the real program the same way.


def smallest():
    digits = [0] * 14
    for i, j, d in pairs():
        digits[i] = 1 if d >= 0 else 1 - d
        digits[j] = digits[i] + d
    return "".join(map(str, digits))


answer = smallest()
assert run(program, answer) == 0
print("Part 2:", answer)
