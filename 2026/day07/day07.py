import fileinput
import re
from abc import ABC, abstractmethod
from fractions import Fraction

import networkx as nx

lines = [line.strip() for line in fileinput.input(files="input.txt")]


class Operation(ABC):
    """One instruction: a way of working out where the location called name is."""

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def needs(self):
        """The names of the locations that must be known first."""

    @abstractmethod
    def locate(self, *points):
        """Return this location's (x, y), given the points of the locations it needs."""

    @abstractmethod
    def equation(self):
        """The same instruction as an equation that doesn't care which locations are known:
        ({name: coefficient}, (x, y)), where the locations times their coefficients
        add up to (x, y)."""

    @abstractmethod
    def label(self):
        """The instruction text after 'NAME is '."""

    def __repr__(self):
        return f"{self.name} is {self.label()}"


class At(Operation):
    def __init__(self, name, x, y):
        super().__init__(name)
        self.x = x
        self.y = y

    def needs(self):
        return []

    def locate(self):
        return self.x, self.y

    def equation(self):
        return {self.name: 1}, (self.x, self.y)

    def label(self):
        return f"at {self.x},{self.y}"


class From(Operation):
    def __init__(self, name, dx, dy, start):
        super().__init__(name)
        self.dx = dx
        self.dy = dy
        self.start = start

    def needs(self):
        return [self.start]

    def locate(self, start):
        x, y = start
        return x + self.dx, y + self.dy

    def equation(self):
        # name - start = (dx, dy)
        return {self.name: 1, self.start: -1}, (self.dx, self.dy)

    def label(self):
        return f"{self.dx:+},{self.dy:+} from {self.start}"


class Between(Operation):
    def __init__(self, name, first, second):
        super().__init__(name)
        self.first = first
        self.second = second

    def needs(self):
        return [self.first, self.second]

    def locate(self, first, second):
        # The puzzle's halfway points are always whole numbers
        return (first[0] + second[0]) // 2, (first[1] + second[1]) // 2

    def equation(self):
        # 2 * name - first - second = (0, 0)
        return {self.name: 2, self.first: -1, self.second: -1}, (0, 0)

    def label(self):
        return f"between {self.first} and {self.second}"


def parse_operation(line):
    """Turn one line of the instructions into an Operation."""
    if match := re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", line):
        name, x, y = match.groups()
        return At(name, int(x), int(y))
    if match := re.fullmatch(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line):
        name, dx, dy, start = match.groups()
        return From(name, int(dx), int(dy), start)
    if match := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
        return Between(*match.groups())
    raise ValueError(f"don't understand: {line}")


def build_graph(lines):
    """Each node is a location, with an edge to every location it needs.

    A location can be described by several lines, or by none at all, so each node
    keeps a list of its operations."""
    graph = nx.DiGraph()
    for line in lines:
        operation = parse_operation(line)
        for name in [operation.name, *operation.needs()]:
            if name not in graph:
                graph.add_node(name, operations=[])
        graph.nodes[operation.name]["operations"].append(operation)
        for needed in operation.needs():
            graph.add_edge(operation.name, needed)
    return graph


def find(graph, name, known):
    """Work backwards from name to locations we can pin down, and return its (x, y),
    or None if there isn't enough information. known remembers earlier results."""
    if name not in known:
        known[name] = None
        for operation in graph.nodes[name]["operations"]:
            points = [find(graph, needed, known) for needed in operation.needs()]
            if None not in points:
                known[name] = operation.locate(*points)
                break
    return known[name]


def eliminate(equation, name, solved):
    """Remove name from equation by subtracting a multiple of solved, in which name
    has coefficient 1."""
    coefficients, (x, y) = equation
    solved_coefficients, (sx, sy) = solved
    factor = coefficients[name]
    result = dict(coefficients)
    for other, coefficient in solved_coefficients.items():
        result[other] = result.get(other, 0) - factor * coefficient
        if result[other] == 0:
            del result[other]
    return result, (x - factor * sx, y - factor * sy)


def solve(operations):
    """Treat the operations as simultaneous equations (Gauss-Jordan elimination) and return
    {name: (x, y)} for every location that they pin down.

    Fractions keep the arithmetic exact."""
    solved = {}  # name -> an equation for name, using only names that aren't in solved
    for operation in operations:
        equation = operation.equation()
        for name in operation.equation()[0]:
            if name in solved:
                equation = eliminate(equation, name, solved[name])
        coefficients, (x, y) = equation
        if not coefficients:  # nothing new: it must agree with what we already have
            if (x, y) != (0, 0):
                raise ValueError(f"contradicts earlier instructions: {operation}")
            continue
        # Pick a location and scale the equation so that its coefficient is 1
        name = next(iter(coefficients))
        scale = Fraction(1) / coefficients[name]
        equation = {n: c * scale for n, c in coefficients.items()}, (x * scale, y * scale)
        for other in solved:
            if name in solved[other][0]:
                solved[other] = eliminate(solved[other], name, equation)
        solved[name] = equation
    # An equation with one name left says exactly where that location is
    return {name: point for name, (coefficients, point) in solved.items() if len(coefficients) == 1}


def all_operations(graph):
    return [operation for _, operations in graph.nodes(data="operations") for operation in operations]


def self_test():
    """Check against the worked example in the puzzle text."""
    example = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B""".splitlines()
    graph = build_graph(example)
    known = {}
    assert find(graph, "SHOVEL", known) == (10185, 13797)
    assert known["B"] == (10623, 13546)
    assert known["D"] == (10501, 13717)
    assert known["C"] == (10410, 13777)
    assert "G" not in known  # working backwards never visits unrelated locations
    assert find(graph, "G", known) is None  # H is never described

    points = solve(all_operations(graph))
    assert points["SHOVEL"] == (10185, 13797)
    assert "G" not in points and "H" not in points
    # P and Q each depend on the other, so neither can be found on its own
    puzzle = ["A is at 0,0", "P is between A and Q", "Q is +10,+4 from P"]
    points = solve([parse_operation(line) for line in puzzle])
    assert points == {"A": (0, 0), "P": (10, 4), "Q": (20, 8)}
    print("self-test passed")


self_test()

graph = build_graph(lines)
print(graph.number_of_nodes(), "locations,", graph.number_of_edges(), "links")

# Part 1
known = {}
x, y = find(graph, "SHOVEL", known)
print(f"{x},{y}")

# Part 2: X is never described, only used to describe something else, and rearranging
# one instruction at a time doesn't reach it. So solve all of the instructions together.
points = solve(all_operations(graph))
assert points["SHOVEL"] == known["SHOVEL"]
x, y = points["X"]
print(f"{x},{y}")
