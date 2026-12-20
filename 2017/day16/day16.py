import fileinput

START = "abcdefghijklmnop"

# Part 1: the order of the programs after one dance.
#
# 1. sX spins (the last X move to the front), xA/B swaps positions A and B,
#    pA/B swaps the programs named A and B.
#
# Part 2: the order after a billion dances.
#
# 2. The dance always does the same thing to the same order, so the orders
#    must repeat. Dance until the starting order comes back (it does within
#    a few dozen dances), then only a billion mod that cycle length dances
#    matter.


def read_moves(path):
    return "".join(fileinput.input(path)).strip().split(",")


def dance(s, moves):
    s = list(s)
    for m in moves:
        if m[0] == "s":
            n = int(m[1:])
            s = s[-n:] + s[:-n]
        elif m[0] == "x":
            a, b = map(int, m[1:].split("/"))
            s[a], s[b] = s[b], s[a]
        else:
            a, b = s.index(m[1]), s.index(m[3])
            s[a], s[b] = s[b], s[a]
    return "".join(s)


def orders(moves, start=START):
    """Every order the dances pass through before the start comes back."""
    seen = [start]  # step 2
    while (nxt := dance(seen[-1], moves)) != start:
        seen.append(nxt)
    return seen


def part2(moves, start=START, dances=1_000_000_000):
    seen = orders(moves, start)
    return seen[dances % len(seen)]


if __name__ == '__main__':
    example = read_moves("test.txt")
    assert dance("abcde", example) == "baedc" and part2(example, "abcde", 2) == "ceadb"
    moves = read_moves("input.txt")
    print("Part 1:", dance(START, moves))
    print("Part 2:", part2(moves))
