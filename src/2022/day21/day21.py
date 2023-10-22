from z3 import Int, z3




def part_1(lines):
    s = z3.Optimize()
    vars = {}
    for l in lines:
        [v, _] = l.split(": ")
        vars[v] = Int(v)
    for l in lines:
        [v, e] = l.split(": ")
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
    s.check()
    m = s.model()
    return m.eval(vars["root"])


def part_2(lines):
    s = z3.Optimize()
    z3_vars = {}
    for l in lines:
        [v, _] = l.split(": ")
        z3_vars[v] = Int(v)
    for l in lines:
        [v, e] = l.split(": ")
        if v == "root":
            v1, op, v2 = e.split(" ")
            s.add(z3_vars[v1] == z3_vars[v2])
            continue
        elif v == "humn":
            continue
        [x, v1, op, v2, *_] = [None] * 10
        try:
            x = int(e)
            s.add(z3_vars[v] == x)
        except:
            v1, op, v2 = e.split(" ")
            if op == "+":
                s.add(z3_vars[v] == z3_vars[v1] + z3_vars[v2])
            elif op == "-":
                s.add(z3_vars[v] == z3_vars[v1] - z3_vars[v2])
            elif op == "*":
                s.add(z3_vars[v] == z3_vars[v1] * z3_vars[v2])
            elif op == "/":
                s.add(z3_vars[v] == z3_vars[v1] / z3_vars[v2])
                s.add(z3_vars[v2] != 0)
    s.check()
    m = s.model()
    return m.eval(z3_vars["humn"])

with open("input.txt") as f:
    lines = [l.strip() for l in f]

print(part_1(lines))
print(part_2(lines))
