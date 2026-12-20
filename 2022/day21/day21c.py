import sys

from z3 import Solver, Int, z3

with open("input.txt") as f:
    lines = [l.strip() for l in f]

print(lines, repr(lines[0]))


vars = {}
for l in lines:
    [v, _] = l.split(": ")
    vars[v] = Int(v)

s = z3.Optimize()

for l in lines:
    [v, e] = l.split(": ")
    if v == "root":
        v1, op, v2 = e.split(" ")
        s.add(vars[v1] == vars[v2])
        continue
    elif v == "humn":
        continue
    [x, v1, op, v2, *_] = [None] * 10
    try:
        x = int(e)
        s.add(vars[v] == x)
    except:
        v1, op, v2 = e.split(" ")
        if op == "+":
            s.add(vars[v] == vars[v1] + vars[v2])
        elif op == "-":
            s.add(vars[v] == vars[v1] - vars[v2])
        elif op == "*":
            s.add(vars[v] == vars[v1] * vars[v2])
        elif op == "/":
            s.add(vars[v] == vars[v1] / vars[v2])
            s.add(vars[v2] != 0)

s.check()
m = s.model()

print(m.eval(vars["humn"]))
