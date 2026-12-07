"""Build equations.html: run ../day07.py, replay its elimination one input line at a time,
and inject the equations and locations into template.html.

Run from anywhere:  python build.py
"""
import json
import os
import runpy
from fractions import Fraction

import networkx as nx

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
TARGETS = ["SHOVEL", "X"]

os.chdir(DAY_DIR)  # day07.py reads input.txt from the current directory
ns = runpy.run_path("day07.py")
graph, points, eliminate = ns["graph"], ns["points"], ns["eliminate"]
operations = [ns["parse_operation"](line) for line in ns["lines"]]


def names_in(equation):
    return [key for key in equation[0] if isinstance(key, str)]


def replay():
    """The same elimination as solve(), in input order, with two extras.

    Each equation i also carries a marker key (an int, where locations are strings), which
    survives elimination and so records how much of equation i went into each result.
    Returns the final equations and the line number at which each location was pinned down."""
    solved, pinned = {}, {}
    for i, operation in enumerate(operations):
        coefficients, total = operation.equation()
        equation = {**coefficients, i: -1}, total
        for name in coefficients:
            if name in solved:
                equation = eliminate(equation, name, solved[name])
        names = names_in(equation)
        if not names:
            continue  # nothing new
        name = names[0]
        scale = Fraction(1) / equation[0][name]
        equation = ({k: c * scale for k, c in equation[0].items()},
                    (equation[1][0] * scale, equation[1][1] * scale))
        for other in solved:
            if name in solved[other][0]:
                solved[other] = eliminate(solved[other], name, equation)
        solved[name] = equation
        for other, result in solved.items():
            if other not in pinned and len(names_in(result)) == 1:
                pinned[other] = i + 1
    return solved, pinned


def multipliers(equation):
    return {key: -c for key, c in equation[0].items() if isinstance(key, int)}


def check(target, used):
    """Multiply out the equations and add them up: only the target should be left."""
    left, x, y = {}, 0, 0
    for i, m in used.items():
        coefficients, total = operations[i].equation()
        for name, c in coefficients.items():
            left[name] = left.get(name, 0) + m * c
        x, y = x + m * total[0], y + m * total[1]
    assert {name: c for name, c in left.items() if c} == {target: 1}
    assert (x, y) == points[target]


def number(value):
    return int(value) if value == int(value) else float(value)


solved, pinned = replay()
assert {name: solved[name][1] for name in pinned} == points

component = {}
used = {}
for t, target in enumerate(TARGETS):
    for name in nx.node_connected_component(graph.to_undirected(), target):
        component[name] = t
    used[target] = multipliers(solved[target])
    check(target, used[target])

data = {
    "targets": TARGETS,
    # [which target's group, {name: coefficient}, [x, y], multiplier for that target or 0]
    "equations": [
        [component[op.name], op.equation()[0], op.equation()[1],
         str(used[TARGETS[component[op.name]]].get(i, 0))]
        for i, op in enumerate(operations)
    ],
    "text": [str(line) for line in ns["lines"]],
    # name: [group] or, if it can be pinned down, [group, x, y, line number, equations used]
    "locations": {
        name: [component[name]] + ([number(points[name][0]), number(points[name][1]), pinned[name],
                                    len(multipliers(solved[name]))] if name in points else [])
        for name in graph
    },
}

with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
    html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
with open(os.path.join(HERE, "equations.html"), "w", encoding="ascii", newline="\n") as f:
    f.write(html)
for target in TARGETS:
    print(target, "uses", len(used[target]), "equations, pinned down at line", pinned[target])
print("wrote", os.path.join(HERE, "equations.html"))
