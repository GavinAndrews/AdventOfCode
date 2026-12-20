import fileinput
import re
from collections import Counter, defaultdict

records = sorted(line.strip() for line in fileinput.input("input.txt") if line.strip())

# Part 1: the guard who sleeps the most, times the minute he is most often
# asleep.
#
# 1. The timestamps sort as text, so sorting puts the records in time order.
# 2. Walk them: "Guard #n begins shift" sets the current guard; "falls
#    asleep" at minute a then "wakes up" at minute b means asleep for
#    minutes a..b-1. Count those minutes per guard.
#
# Part 2: of all guards, which one is most often asleep on the same minute?
# Guard ID times that minute.

asleep = defaultdict(Counter)  # guard -> minute -> times asleep
for rec in records:  # step 2
    minute = int(rec[15:17])
    if m := re.search(r"#(\d+)", rec):
        guard = int(m[1])
    elif "falls asleep" in rec:
        start = minute
    else:
        asleep[guard].update(range(start, minute))

sleepiest = max(asleep, key=lambda g: asleep[g].total())
print("Part 1:", sleepiest * asleep[sleepiest].most_common(1)[0][0])
guard, (minute, _) = max(((g, c.most_common(1)[0]) for g, c in asleep.items()), key=lambda t: t[1][1])
print("Part 2:", guard * minute)
