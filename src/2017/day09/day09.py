import fileinput

stream = "".join(fileinput.input("input.txt")).strip()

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

score = depth = garbage_chars = 0
in_garbage = skip = False
for ch in stream:
    if skip:
        skip = False
    elif in_garbage:
        if ch == "!":
            skip = True
        elif ch == ">":
            in_garbage = False
        else:
            garbage_chars += 1
    elif ch == "<":
        in_garbage = True
    elif ch == "{":  # step 2
        depth += 1
        score += depth
    elif ch == "}":
        depth -= 1
print("Part 1:", score)
print("Part 2:", garbage_chars)
