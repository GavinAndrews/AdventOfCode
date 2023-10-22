import re
from enum import Enum

from z3 import *

conditions = {}
your_ticket = None
nearby_tickets = list()


def parse_file(fname):
    global your_ticket, conditions, nearby_tickets

    class States(Enum):
        CONDITIONS = 1
        YOUR_TICKET = 2
        OTHER_TICKETS = 3

    state = States.CONDITIONS

    with open(fname) as fp:
        for cnt, line in enumerate(fp):
            line = line.strip()
            if len(line) == 0:
                continue
            if line == "your ticket:":
                state = States.YOUR_TICKET
                continue
            elif line == "nearby tickets:":
                state = States.OTHER_TICKETS
                continue
            if state == States.CONDITIONS:
                z = re.match("(.*): (\d+)\-(\d+) or (\d+)\-(\d+)", line)
                p = list(map(int, z.groups()[1:]))
                conditions[z.groups()[0]] = [(p[0], p[1]), (p[2], p[3])]
            elif state == States.YOUR_TICKET:
                your_ticket = list(map(int, line.split(",")))
            elif state == States.OTHER_TICKETS:
                nearby_tickets.append(list(map(int, line.split(","))))


# INPUT_FILE = 'example2.txt'
INPUT_FILE = 'input.txt'

parse_file(INPUT_FILE)

print(conditions)
print(your_ticket)
print(nearby_tickets)

bad = []
valid_tickets = []

for ticket in nearby_tickets:
    valid = True
    for v in ticket:
        v = int(v)
        ok = False
        for condition in conditions.values():
            for l, h in condition:
                if l <= v <= h:
                    ok = True
        if not ok:
            bad.append(v)
            valid = False
    if valid:
        valid_tickets.append(ticket)
print(f"Bad Score: {sum(bad)}")

# Part 2

solver = Solver()
ps = [Int(f"p{i}") for i in range(len(conditions))]
solver.add(Distinct(*ps))
for p in ps:
    solver.add(p >= 0)
    solver.add(p < len(conditions))

for ticket in valid_tickets:
    for i, v in enumerate(ticket):
        v = int(v)
        for ri, rule in enumerate(conditions.values()):
            r1, r2 = rule
            r1l, r1h = r1
            r2l, r2h = r2
            solver.add(Implies(ps[ri] == i, Or(
                And(v >= r1l, v <= r1h),
                And(v >= r2l, v <= r2h)
            )))

assert solver.check() == sat
m = solver.model()

acc = 1
for i, n in enumerate(conditions.keys()):
    if not n.startswith("departure"):
        continue
    ti = m.eval(ps[i]).as_long()
    acc *= your_ticket[ti]
print(f"Acc {acc}")
