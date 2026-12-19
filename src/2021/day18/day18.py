import fileinput

lines = [line.strip() for line in fileinput.input("input.txt") if line.strip()]

# Part 1: add the snailfish numbers in order, reducing after each addition,
# and give the magnitude of the final sum.
#
# 1. Every rule only cares about the regular numbers, in left-to-right order,
#    and how deeply each is nested: "the first regular number to the left",
#    "nested inside four pairs", "the leftmost number 10 or greater". So
#    rather than a tree, store a snailfish number as a flat list of
#    [value, depth] in reading order, where depth counts the brackets around
#    the number. [[1,2],3] is [[1, 2], [2, 2], [3, 1]].
# 2. Parsing: walk the text; "[" goes one deeper, "]" one shallower, and
#    each digit run is a number at the current depth. (The input only has
#    single digits, but reading runs costs nothing.)
# 3. Adding two numbers wraps both in one more pair: concatenate the lists
#    and add 1 to every depth.
# 4. Explode: a pair nested inside four pairs has its numbers at depth 5.
#    Nothing can be deeper (each addition goes one level deeper than an
#    already reduced number, and is reduced right away), so the leftmost
#    depth-5 number and the one after it are that pair. Add its left value
#    to the number before it in the list and its right value to the number
#    after it (if they exist), then replace the two with a 0 at depth 4.
# 5. Split: the leftmost number of 10 or more becomes two numbers one level
#    deeper, n // 2 and n - n // 2.
# 6. Reduce: explode while anything can explode; only then split once, and
#    go back to looking for explosions (a split can create a depth-5 pair).
# 7. Magnitude: the deepest numbers always come in pairs of two neighbours
#    (two adjacent numbers at the deepest level are the two sides of one
#    pair). Repeatedly replace the leftmost deepest neighbours a, b with
#    3a + 2b one level up, until one number is left.


def parse(text):  # step 2
    number, depth, i = [], 0, 0
    while i < len(text):
        c = text[i]
        if c == "[":
            depth += 1
        elif c == "]":
            depth -= 1
        elif c.isdigit():
            j = i
            while text[j + 1].isdigit():
                j += 1
            number.append([int(text[i:j + 1]), depth])
            i = j
        i += 1
    return number


def explode(number):  # step 4; returns True if something exploded
    for i, (value, depth) in enumerate(number):
        if depth > 4:
            (left, _), (right, _) = number[i], number[i + 1]
            if i > 0:
                number[i - 1][0] += left
            if i + 2 < len(number):
                number[i + 2][0] += right
            number[i:i + 2] = [[0, depth - 1]]
            return True
    return False


def split(number):  # step 5; returns True if something split
    for i, (value, depth) in enumerate(number):
        if value >= 10:
            number[i:i + 1] = [[value // 2, depth + 1], [value - value // 2, depth + 1]]
            return True
    return False


def add(a, b):  # steps 3 and 6
    number = [[value, depth + 1] for value, depth in a + b]
    while explode(number) or split(number):  # `or` only splits once nothing explodes
        pass
    return number


def magnitude(number):  # step 7
    number = [pair[:] for pair in number]
    while len(number) > 1:
        deepest = max(depth for _, depth in number)
        i = next(i for i, (_, depth) in enumerate(number) if depth == deepest)
        number[i:i + 2] = [[3 * number[i][0] + 2 * number[i + 1][0], deepest - 1]]
    return number[0][0]


def show(number):
    """Back to the puzzle's bracket notation, for checking against its examples."""
    out, open_pairs = "", []  # how many elements each open pair holds so far
    for value, depth in number:
        if open_pairs and open_pairs[-1] == 1:
            out += ","
        while len(open_pairs) < depth:  # open the pairs this number sits in
            if open_pairs:
                open_pairs[-1] += 1
            out += "["
            open_pairs.append(0)
        out += str(value)
        open_pairs[-1] += 1
        while open_pairs and open_pairs[-1] == 2:  # close every pair now complete
            out += "]"
            open_pairs.pop()
    return out


numbers = [parse(line) for line in lines]
total = numbers[0]
for number in numbers[1:]:
    total = add(total, number)
print("Part 1:", magnitude(total))

# Part 2: the largest magnitude from adding just two different numbers.
#
# 8. Addition isn't commutative (x + y puts x on the left, which weighs 3
#    against 2, and reduction runs left to right), so try every ordered
#    pair: 100 numbers give 100 * 99 = 9,900 sums, which is quick.
# 9. add() builds a fresh list for its result, so the parsed numbers are
#    never changed and each can be reused in many sums.

print("Part 2:", max(magnitude(add(a, b)) for a in numbers for b in numbers if a is not b))
