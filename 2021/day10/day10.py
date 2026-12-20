import fileinput

lines = [line.strip() for line in fileinput.input("input.txt") if line.strip()]

# Part 1: the total syntax error score of the corrupted lines.
#
# 1. Read each line left to right with a stack of the chunks still open. An
#    opening character pushes the closer it is waiting for; a closing
#    character must equal the top of the stack, which it pops.
# 2. A closer that doesn't match is the line's first illegal character: the
#    line is corrupted, so stop there.
# 3. If the line runs out without that happening, it is incomplete (or, in
#    principle, complete), and what is left on the stack is still open.
# 4. Add up the error scores of the first illegal characters.

CLOSER = {"(": ")", "[": "]", "{": "}", "<": ">"}
ERROR_SCORE = {")": 3, "]": 57, "}": 1197, ">": 25137}


def check(line):
    """Return ("corrupted", first illegal character, its index) or ("incomplete", closers needed, None)."""
    stack = []  # step 1
    for i, ch in enumerate(line):
        if ch in CLOSER:
            stack.append(CLOSER[ch])
        elif stack and ch == stack[-1]:
            stack.pop()
        else:  # step 2
            return "corrupted", ch, i
    return "incomplete", "".join(reversed(stack)), None  # step 3


results = [check(line) for line in lines]
print("Part 1:", sum(ERROR_SCORE[ch] for kind, ch, _ in results if kind == "corrupted"))  # step 4

# Part 2: the middle autocomplete score of the incomplete lines.
#
# 5. The completion string is just the stack from step 3 read top first:
#    the most recently opened chunk has to close first.
# 6. Score it as a base-5 number with digits ) 1, ] 2, } 3, > 4.
# 7. Sort the scores and take the middle one (the puzzle promises an odd
#    number of them).

COMPLETE_SCORE = {")": 1, "]": 2, "}": 3, ">": 4}


def autocomplete_score(completion):  # step 6
    score = 0
    for ch in completion:
        score = score * 5 + COMPLETE_SCORE[ch]
    return score


scores = sorted(autocomplete_score(rest) for kind, rest, _ in results if kind == "incomplete")
assert len(scores) % 2 == 1 and all(rest for kind, rest, _ in results if kind == "incomplete")
print("Part 2:", scores[len(scores) // 2])  # step 7
