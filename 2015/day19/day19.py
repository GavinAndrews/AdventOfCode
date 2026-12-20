import fileinput
import re

from collections import deque


def read_machine(name):
    lines = [line.strip() for line in fileinput.input(name) if line.strip()]
    return [tuple(line.split(" => ")) for line in lines[:-1]], lines[-1]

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
# 4. The asserts check the shape that argument relies on. The puzzle's
#    small examples don't have it (there e becomes a single token), so
#    they are checked by a plain breadth-first search instead.

def one_step(rules, molecule):
    made = set()
    for a, b in rules:  # step 1
        for m in re.finditer(a, molecule):
            made.add(molecule[:m.start()] + b + molecule[m.end():])
    return made


def part1(rules, molecule):
    return len(one_step(rules, molecule))


def part2(rules, molecule):
    tokens = re.findall(r"[A-Z][a-z]?", molecule)
    assert not any(a in ("Rn", "Y", "Ar") for a, _ in rules)  # step 4
    assert all(len(re.findall(r"[A-Z][a-z]?", b)) - b.count("Rn") - b.count("Ar") - 2 * b.count("Y") == 2 for a, b in rules)
    return len(tokens) - tokens.count("Rn") - tokens.count("Ar") - 2 * tokens.count("Y") - 1  # step 3


def fewest_steps(rules, molecule):
    """Breadth-first from "e", for the small examples only."""
    q, seen = deque([("e", 0)]), {"e"}
    while q:
        m, d = q.popleft()
        if m == molecule:
            return d
        for n in one_step(rules, m):
            if n not in seen and len(n) <= len(molecule):
                seen.add(n)
                q.append((n, d + 1))


if __name__ == '__main__':
    rules, molecule = read_machine("test.txt")
    assert part1(rules, "HOH") == 4 and part1(rules, "HOHOHO") == 7
    rules, molecule = read_machine("test2.txt")
    assert fewest_steps(rules, "HOH") == 3 and fewest_steps(rules, "HOHOHO") == 6
    rules, molecule = read_machine("input.txt")
    print("Part 1:", part1(rules, molecule))
    print("Part 2:", part2(rules, molecule))
