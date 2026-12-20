import fileinput
import itertools

# Part 1: the frequency after all the changes: their sum.
#
# Part 2: the first frequency reached twice, going round the list of
# changes as many times as needed.
#
# 1. Keep a running total over itertools.cycle(changes) and a set of the
#    frequencies seen (starting with 0); stop at the first repeat.

def read_changes(path):
    return [int(line) for line in fileinput.input(path) if line.strip()]


def part2(changes):
    seen, freq = {0}, 0
    for change in itertools.cycle(changes):  # step 1
        freq += change
        if freq in seen:
            return freq
        seen.add(freq)


if __name__ == '__main__':
    for name, total, twice in (("test.txt", 3, 2), ("test2.txt", 0, 0), ("test3.txt", 4, 10), ("test4.txt", 4, 5), ("test5.txt", 1, 14)):
        changes = read_changes(name)
        assert (sum(changes), part2(changes)) == (total, twice), name
    changes = read_changes("input.txt")
    print("Part 1:", sum(changes))
    print("Part 2:", part2(changes))
