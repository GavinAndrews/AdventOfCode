# 1. Reading the notes.
#    The row of pots is kept as the set of pot numbers holding a plant, so it
#    can grow in both directions without bounds. Only the rules that give a
#    plant matter: any window not listed (the example lists only those) leaves
#    the pot empty. Each rule is stored as a 5-bit number, a bit per pot.
#
# 2. One generation.
#    Only a pot within two of a plant can hold a plant next time, so the pots
#    from min - 2 to max + 2 are enough. Slide a 5-pot window along: shift the
#    window's bits left one, bring in the pot two to the right, drop the bit
#    that falls off, and look the window up in the set of plant rules.
#
# 3. Fifty billion generations.
#    Simulating them is out of the question. But the rules soon settle the
#    plants into a fixed pattern that just slides along: the shape repeats
#    exactly, moved by the same number of pots each generation. So keep the
#    shape (the pot numbers less the first one) and, once it is the same as last
#    generation, every later generation is the same plants shifted by the same
#    step. Then sum(generation N) = sum(now) + (N - now) * step * plants,
#    because every one of the plants moves by step each generation.


def read(fname):
    lines = [l.strip() for l in open(fname) if l.strip()]
    state = {i for i, ch in enumerate(lines[0].split(": ")[1]) if ch == "#"}
    grows = set()
    for line in lines[1:]:
        pattern, result = line.split(" => ")
        if result == "#":
            grows.add(int(pattern.replace("#", "1").replace(".", "0"), 2))  # step 1
    return state, grows


def step(state, grows):
    new = set()
    lo, hi = min(state), max(state)
    window = 0
    for i in range(lo - 4, hi + 3):
        window = ((window << 1) | ((i + 2) in state)) & 0b11111  # step 2: pots i-2 .. i+2
        if window in grows:
            new.add(i)
    return new


def part1(state, grows):
    for _ in range(20):
        state = step(state, grows)
    return sum(state)


def part2(state, grows, generations=50_000_000_000):
    shape = None
    for gen in range(1, generations + 1):
        before = state
        state = step(state, grows)
        lo = min(state)
        new_shape = tuple(sorted(p - lo for p in state))
        if new_shape == shape:  # step 3: the pattern now only slides
            shift = lo - min(before)
            return sum(state) + (generations - gen) * shift * len(state)
        shape = new_shape
    return sum(state)


if __name__ == '__main__':
    assert part1(*read("test.txt")) == 325
    state, grows = read("input.txt")
    print(f"Part 1: {part1(state, grows)}")
    print(f"Part 2: {part2(state, grows)}")
