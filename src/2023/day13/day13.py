import fileinput
from itertools import combinations

lines = list(fileinput.input(files="input.txt"))



def process2(zlines):
    print(f"Process: {zlines}")

    h = len(zlines)
    w = max([len(l) for l in zlines])

    rows = zlines
    cols = list()
    for i in range(w):
        col = ""
        for j in range(h):
            col = col + zlines[j][i]
        cols.append(col)

    score = None

    for i, j in combinations(range(w), 2):
        if cols[i] == cols[j] and abs(i-j) == 1:
            good = True
            for d in range(0, -(i+1), -1):
                #print(f"i{i} j{j} d{d} {i-d} {i+d+1}")
                if (i+d)>=0 and (i+1-d)<w and cols[i+d] != cols[i+1-d]:
                    good = False
                    break
            if good:
                print(f"Col {i} {j}")
                score = i+1

    for i, j in combinations(range(h), 2):
        if rows[i] == rows[j] and abs(i-j) == 1:
            good = True
            for d in range(0, -(i+1), -1):
                #print(f"i{i} j{j} d{d} {i-d} {i+d+1}")
                if (i+d)>=0 and (i+1-d)<h and rows[i+d] != rows[i+1-d]:
                    good = False
                    break
            if good:
                print(f"Row {i} {j}")
                score = (i+1)*100
    return score


def process(lines):
    print(f"Process: {lines}")

    h = len(lines)
    w = max([len(l) for l in lines])

    no_smudge_score = process2(lines)

    score = None
    for si in range(h):
        for sj in range(w):

            new_lines = list()
            for i in range(h):
                if i != si:
                    new_lines.append(lines[i])
                else:
                    l = ""
                    for index, c in enumerate(lines[i]):
                        if index == sj:
                            l = l + ('#' if c == "." else ".")
                        else:
                            l = l + c
                    new_lines.append(l)

            smudge_score = process2(new_lines)
            if smudge_score is not None and smudge_score != no_smudge_score:
                score = smudge_score

    return score



puzzle_lines = list()

total_score = 0

for l in lines:
    if l == "\n":
        score = process(puzzle_lines)
        if score is not None:
            total_score += score
        puzzle_lines = list()
    else:
        puzzle_lines.append(l.strip())

score = process(puzzle_lines)
if score is not None:
    total_score += score

print(total_score)

