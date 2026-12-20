import ast
import fileinput



def read_strings(name):
    return [line.strip() for line in fileinput.input(name) if line.strip()]

# Part 1: characters of code minus characters in memory, over all strings.
#
# 1. Each line is a double-quoted string literal using \\, \" and \xHH, the
#    same escapes Python uses, so ast.literal_eval decodes it exactly.
#    (\xHH becomes one character, which is all that matters for a count.)

def part1(strings):
    return sum(len(s) - len(ast.literal_eval(s)) for s in strings)

# Part 2: encode each string again; how many characters does that add?
#
# 2. Encoding wraps the string in two new quotes and puts a backslash in
#    front of every " and \ in it, so the growth is 2 + their count.

def part2(strings):
    return sum(2 + s.count('"') + s.count("\\") for s in strings)


if __name__ == '__main__':
    example = read_strings("test.txt")
    assert part1(example) == 12 and part2(example) == 19
    strings = read_strings("input.txt")
    print("Part 1:", part1(strings))
    print("Part 2:", part2(strings))
