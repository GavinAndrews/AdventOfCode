import fileinput

lines = list(fileinput.input(files="input.txt"))


# lines = list(fileinput.input(files="example2.txt"))
# lines = list(fileinput.input(files="example1.txt"))


def get_chunk():
    stuff = list()
    for line in lines:
        if line == "\n":
            yield stuff
            stuff = list()
        else:
            line = line.strip()
            if len(line) > 0:
                stuff.append(line.replace(" ", ""))
    if len(stuff) > 0:
        yield stuff


def solve(part):
    total = 0
    total2 = 0

    for family_questionnaires in get_chunk():
        print(f"Group Questionnaires {family_questionnaires} ", end=" ")

        found = {}

        number_in_group = len(family_questionnaires)

        for p in family_questionnaires:

            for c in p:
                if c not in found:
                    found[c] = 1
                else:
                    found[c] = found[c] + 1

        # print(found)
        answered = len(found.keys())
        print(f"Any: {answered}", end=" ")

        newDict = dict(filter(lambda elem: elem[1] == number_in_group, found.items()))
        complete_answered = len(newDict.keys())
        print(f"All: {complete_answered}")

        total = total + answered
        total2 = total2 + complete_answered

    return total, total2


print(solve(1))

# Another Solution....
from functools import partial, reduce

data = list(map(list, map(partial(map, set), map(str.split, open('input.txt').read().split('\n\n')))))

print(sum(map(len, map(partial(reduce, set.union), data))))
print(sum(map(len, map(partial(reduce, set.intersection), data))))
