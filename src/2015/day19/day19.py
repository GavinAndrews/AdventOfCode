import fileinput
import re

lines = [line.strip() for line in fileinput.input("input.txt") if line.strip()]
rules = [tuple(line.split(" => ")) for line in lines[:-1]]
molecule = lines[-1]

# Part 1: how many distinct molecules can one replacement make?
#
# 1. For every rule a => b and every place a occurs in the molecule, replace
#    that one occurrence; collect the results in a set.
#
# Part 2: the fewest steps to build the molecule starting from "e".
#
# 2. A general search is hopeless, but the rules have a special shape. Read
#    elements as tokens (a capital letter and any lower-case letter after
#    it). Every rule turns one token into either two tokens, or into the
#    pattern X Rn Y Ar, X Rn Y Y Ar, or X Rn Y Y Y Ar with Y-separated parts
#    (Rn, Y and Ar never appear on the left of a rule: they act like "(",
#    "," and ")").
# 3. So each step adds one token, plus 2 for an Rn...Ar pair, plus 2 more for
#    each Y. Starting from one token (e), the number of steps is therefore
#        tokens - #Rn - #Ar - 2 * #Y - 1
#    whatever order the rules are used in.
# 4. The asserts check the shape that argument relies on.

made = set()
for a, b in rules:  # step 1
    for m in re.finditer(a, molecule):
        made.add(molecule[:m.start()] + b + molecule[m.end():])
print("Part 1:", len(made))

tokens = re.findall(r"[A-Z][a-z]?", molecule)
assert not any(a in ("Rn", "Y", "Ar") for a, _ in rules)  # step 4
assert all(len(re.findall(r"[A-Z][a-z]?", b)) - b.count("Rn") - b.count("Ar") - 2 * b.count("Y") == 2 for a, b in rules if a != "e")
print("Part 2:", len(tokens) - tokens.count("Rn") - tokens.count("Ar") - 2 * tokens.count("Y") - 1)  # step 3
