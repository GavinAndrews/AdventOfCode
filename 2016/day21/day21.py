import fileinput
import itertools

# Part 1: scramble "abcdefgh" with the listed operations.
#
# 1. Work on a list of letters. The operations are swaps (by position or by
#    letter), rotations (left/right by n, or "based on" a letter's index:
#    1 + index, plus 1 more if the index was at least 4), reversing a span,
#    and moving one letter to another position.
#
# Part 2: un-scramble "fbgdceah".
#
# 2. Undoing "rotate based on" is awkward, but there are only 8! = 40,320
#    passwords: scramble each one and keep the one that gives fbgdceah.


def read_steps(path):
    return [line.split() for line in fileinput.input(path) if line.strip()]


def scramble(steps, word, trace=None):
    """trace(s) sees the letters after each operation."""
    s = list(word)
    for st in steps:
        if st[0] == "swap" and st[1] == "position":
            x, y = int(st[2]), int(st[5])
            s[x], s[y] = s[y], s[x]
        elif st[0] == "swap":
            x, y = s.index(st[2]), s.index(st[5])
            s[x], s[y] = s[y], s[x]
        elif st[0] == "rotate" and st[1] in ("left", "right"):
            n = int(st[2]) % len(s)
            s = s[n:] + s[:n] if st[1] == "left" else s[-n:] + s[:-n] if n else s
        elif st[0] == "rotate":
            i = s.index(st[6])
            n = (1 + i + (i >= 4)) % len(s)
            s = s[-n:] + s[:-n] if n else s
        elif st[0] == "reverse":
            x, y = int(st[2]), int(st[4])
            s[x:y + 1] = s[x:y + 1][::-1]
        elif st[0] == "move":
            ch = s.pop(int(st[2]))
            s.insert(int(st[5]), ch)
        if trace is not None:
            trace(s)
    return "".join(s)


def part2(steps, target):
    found = [p for p in map("".join, itertools.permutations(sorted(target))) if scramble(steps, p) == target]  # step 2
    assert len(found) == 1
    return found[0]


if __name__ == '__main__':
    assert scramble(read_steps("test.txt"), "abcde") == "decab"
    steps = read_steps("input.txt")
    print("Part 1:", scramble(steps, "abcdefgh"))
    print("Part 2:", part2(steps, "fbgdceah"))
