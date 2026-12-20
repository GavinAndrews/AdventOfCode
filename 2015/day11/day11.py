import fileinput

# Part 1: Santa's next password after his current one.
#
# 1. A password is 8 lower-case letters; "incrementing" it is counting in
#    base 26 with a = 0 ... z = 25, carrying from the right.
# 2. A valid one has a straight of three increasing letters (abc, xyz...),
#    none of i, o, l, and two different non-overlapping pairs (aa, bb).
# 3. Speed-up: if a forbidden letter appears, every password until it
#    changes is invalid too, so jump straight past it: bump that letter and
#    set everything after it to a.
# 4. Increment until valid.

LETTERS = "abcdefghijklmnopqrstuvwxyz"


def increment(p):  # step 1
    digits = [LETTERS.index(ch) for ch in p]
    i = len(digits) - 1
    while digits[i] == 25:
        digits[i] = 0
        i -= 1
    digits[i] += 1
    return "".join(LETTERS[d] for d in digits)


def valid(p):  # step 2
    straight = any(ord(a) + 1 == ord(b) and ord(b) + 1 == ord(c) for a, b, c in zip(p, p[1:], p[2:]))
    pairs = {a for a, b in zip(p, p[1:]) if a == b}  # "aaa" gives one pair letter, and can't make two pairs
    return straight and len(pairs) >= 2 and not set(p) & set("iol")


def next_password(p, trace=None):
    p = increment(p)
    while not valid(p):
        if trace is not None:
            trace(p)
        for i, ch in enumerate(p):  # step 3
            if ch in "iol":
                p = p[:i] + chr(ord(ch) + 1) + "a" * (len(p) - i - 1)
                break
        else:
            p = increment(p)
    return p


# Part 2: the one after that. Same search again from part 1's answer.

if __name__ == '__main__':
    assert not valid("hijklmmn") and not valid("abbceffg") and not valid("abbcegjk")
    assert next_password("abcdefgh") == "abcdffaa" and next_password("ghijklmn") == "ghjaabcc"
    start = next(line.strip() for line in fileinput.input("input.txt") if line.strip())
    first = next_password(start)
    print("Part 1:", first)
    print("Part 2:", next_password(first))
