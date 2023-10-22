import fileinput

lines = list(map(lambda s: s.strip(), fileinput.input(files="input.txt")))


# lines = list(map(lambda s: s.strip(), fileinput.input(files="test.txt")))


class Position:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self) -> str:
        return f"({self.x},{self.y})"

    def __eq__(self, o: object) -> bool:
        return self.x == o.x and self.y == o.y

    def __ne__(self, o: object) -> bool:
        return self.x != o.x or self.y != o.y

    def __hash__(self) -> int:
        return 1001 * self.x + self.y


def adjust_tail(knot1, knot2):
    # On same horizontal
    if knot1.y == knot2.y:
        if knot1.x < knot2.x and (knot2.x - knot1.x) > 1:
            knot2.x = knot2.x - 1
        elif knot1.x > knot2.x and (knot1.x - knot2.x) > 1:
            knot2.x = knot2.x + 1
    # On same vertical
    elif knot1.x == knot2.x:
        if knot1.y < knot2.y and (knot2.y - knot1.y) > 1:
            knot2.y = knot2.y - 1
        elif knot1.y > knot2.y and (knot1.y - knot2.y) > 1:
            knot2.y = knot2.y + 1
    else:
        dx = knot1.x - knot2.x
        dy = knot1.y - knot2.y
        if abs(dx) > 1 or abs(dy) > 1:
            # Time to move
            if dx > 1:
                dx = 1
                dy = 1 if knot1.y > knot2.y else -1
            elif dx < -1:
                dx = -1
                dy = 1 if knot1.y > knot2.y else -1
            elif dy > 1:
                dx = 1 if knot1.x > knot2.x else -1
                dy = 1
            elif dy < -1:
                dx = 1 if knot1.x > knot2.x else -1
                dy = -1
            knot2.x = knot2.x + dx
            knot2.y = knot2.y + dy


def move(rope, dx, dy):
    knot = rope[0]
    knot.x = knot.x + dx
    knot.y = knot.y + dy
    for i in range(0, len(rope) - 1):
        adjust_tail(rope[i], rope[i + 1])


def move_right(rope):
    move(rope, 1, 0)


def move_left(rope):
    move(rope, -1, 0)


def move_up(rope):
    move(rope, 0, 1)


def move_down(rope):
    move(rope, 0, -1)


def solve(rope):
    visted = set()
    visted.add(Position(rope[-1].x, rope[-1].y))
    for l in lines:
        n = int(l[2:])
        for i in range(0, n):
            if l[0] == "L":
                move_left(rope)
            elif l[0] == "R":
                move_right(rope)
            elif l[0] == "U":
                move_up(rope)
            elif l[0] == "D":
                move_down(rope)
            visted.add(Position(rope[-1].x, rope[-1].y))
    return len(visted)


rope2 = [Position(0, 0), Position(0, 0)]
print(solve(rope2))

rope10 = [Position(0, 0), Position(0, 0), Position(0, 0), Position(0, 0), Position(0, 0), Position(0, 0),
          Position(0, 0), Position(0, 0), Position(0, 0), Position(0, 0)]
print(solve(rope10))

# for p in visted:
#     print(p)
#
# for y in range(5, -1, -1):
#     for x in range(0, 5+1):
#         p = Position(x,y)
#         print("#" if p in visted else ".", end="")
#     print()
