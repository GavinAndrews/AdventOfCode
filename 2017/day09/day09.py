# Part 1: the total score of the groups.
#
# 1. Read the stream one character at a time with two flags: inside garbage
#    (between < and >) and "skip the next character" (after !, which works
#    inside garbage only, the only place it appears).
# 2. Outside garbage, { opens a group one deeper than the one around it; its
#    score is its depth. } closes it.
#
# Part 2: the number of characters inside garbage, not counting the < > or
# anything cancelled by !.

SCORES = [1, 6, 5, 16, 1, 9, 9, 3]  # test.txt .. test8.txt
GARBAGE = [0, 17, 3, 2, 0, 0, 10]  # test9.txt .. test15.txt


def read_stream(path):
    with open(path) as f:
        return f.read().strip()


def process(stream, trace=None):
    """(total score, garbage characters); trace(i, kind, depth) sees each character's role."""
    score = depth = garbage_chars = 0
    in_garbage = skip = False
    for i, ch in enumerate(stream):
        if skip:
            skip, kind = False, "cancelled"
        elif in_garbage:
            if ch == "!":
                skip, kind = True, "bang"
            elif ch == ">":
                in_garbage, kind = False, "garbage-end"
            else:
                garbage_chars += 1
                kind = "garbage"
        elif ch == "<":
            in_garbage, kind = True, "garbage-start"
        elif ch == "{":  # step 2
            depth += 1
            score += depth
            kind = "open"
        elif ch == "}":
            depth -= 1
            kind = "close"
        else:
            kind = "comma"
        if trace is not None:
            trace(i, kind, depth)
    return score, garbage_chars


if __name__ == '__main__':
    for k, want in enumerate(SCORES):
        assert process(read_stream("test.txt" if k == 0 else f"test{k + 1}.txt"))[0] == want
    for k, want in enumerate(GARBAGE):
        assert process(read_stream(f"test{k + 9}.txt"))[1] == want
    score, garbage = process(read_stream("input.txt"))
    print("Part 1:", score)
    print("Part 2:", garbage)
