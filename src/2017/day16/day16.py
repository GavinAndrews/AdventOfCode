import fileinput

moves = "".join(fileinput.input("input.txt")).strip().split(",")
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


def dance(s):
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


print("Part 1:", dance(START))

seen = [START]  # step 2
while (nxt := dance(seen[-1])) != START:
    seen.append(nxt)
print("Part 2:", seen[1_000_000_000 % len(seen)])
