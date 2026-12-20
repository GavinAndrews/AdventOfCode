import fileinput
import re
from collections import Counter, defaultdict

# Part 1: the guard who sleeps the most, times the minute that guard is most
# often asleep.
#
# 1. The timestamps sort as text, so sorting puts the records in time order.
# 2. Walk them: "Guard #n begins shift" sets the current guard; "falls
#    asleep" at minute a then "wakes up" at minute b means asleep for
#    minutes a..b-1. Count those minutes per guard.
#
# Part 2: of all guards, which one is most often asleep on the same minute?
# Guard ID times that minute.

def read_records(path):
    return sorted(line.strip() for line in fileinput.input(path) if line.strip())  # step 1


def sleep_minutes(records):
    asleep = defaultdict(Counter)  # guard -> minute -> times asleep
    for rec in records:  # step 2
        minute = int(rec[15:17])
        if m := re.search(r"#(\d+)", rec):
            guard = int(m[1])
        elif "falls asleep" in rec:
            start = minute
        else:
            asleep[guard].update(range(start, minute))
    return asleep


def part1(asleep):
    sleepiest = max(asleep, key=lambda g: asleep[g].total())
    return sleepiest * asleep[sleepiest].most_common(1)[0][0]


def part2(asleep):
    guard, (minute, _) = max(((g, c.most_common(1)[0]) for g, c in asleep.items()), key=lambda t: t[1][1])
    return guard * minute


if __name__ == '__main__':
    example = sleep_minutes(read_records("test.txt"))
    assert (part1(example), part2(example)) == (240, 4455)
    asleep = sleep_minutes(read_records("input.txt"))
    print("Part 1:", part1(asleep))
    print("Part 2:", part2(asleep))
