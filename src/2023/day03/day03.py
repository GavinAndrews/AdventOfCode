import fileinput

class Point:
    def __init__(self,x,y) -> None:
        self.x = x
        self.y = y

    def __hash__(self) -> int:
        return self.x * 1000000 + self.y

    def __eq__(self, o: object) -> bool:
        return o.x == self.x and o.y == self.y

    def __str__(self) -> str:
        return f"Point {self.x},{self.y}"


class PartNumber:

    def __init__(self, value, x, y) -> None:
        super().__init__()
        self.value = value
        self.p = Point(x,y)

    def __str__(self) -> str:
        return f"PN# {self.value} at {self.p.x},{self.p.y}"

    def neigbours(self):
        neighbours = set()
        for x in range(self.p.x, self.p.x+len(self.value)):
            neighbours.add(Point(x, self.p.y))
            neighbours.add(Point(x-1, self.p.y))
            neighbours.add(Point(x+1, self.p.y))
            neighbours.add(Point(x, self.p.y - 1))
            neighbours.add(Point(x, self.p.y + 1))
            neighbours.add(Point(x-1, self.p.y - 1 ))
            neighbours.add(Point(x-1, self.p.y + 1 ))
            neighbours.add(Point(x+1, self.p.y - 1 ))
            neighbours.add(Point(x+1, self.p.y + 1 ))
        return neighbours


class Symbol:

    def __init__(self, value, x, y) -> None:
        super().__init__()
        self.value = value
        self.p = Point(x,y)

    def __str__(self) -> str:
        return f"SYMBOL {self.value} at {self.p.x},{self.p.y}"




lines = list(fileinput.input(files="input.txt"))

part_numbers = list()
symbols = list()

for y, l in enumerate(lines):
    x = 0
    current = ""
    for c in l.strip() + ".":
        if "0" <= c <= "9":
            current += c
        else:
            if len(current) > 0:
                pn = PartNumber(current, x - len(current), y)
                part_numbers.append(pn)
                current = ""
            if c != ".":
                symbols.append(Symbol(c, x, y))

        x += 1

for p in part_numbers:
    print(p)

symbol_map = dict()
for s in symbols:
    symbol_map[s.p] = s


sum = 0
for p in part_numbers:
    n = p.neigbours()
    found = False
    for pp in n:
        if pp in symbol_map:
            found = True
            break
    print(f"{p} {found}")
    if found:
        sum += int(p.value)

print(sum)

psum = 0
for s in symbols:
    if s.value != "*":
        continue
    count = 0
    product = 1
    for p in part_numbers:
        n = p.neigbours()
        if s.p in n:
            print(f"{s} near {p}")
            count += 1
            product *= int(p.value)
    if count == 2:
        print(f"Product {product}")
        psum += product

print(f"Psum {psum}")