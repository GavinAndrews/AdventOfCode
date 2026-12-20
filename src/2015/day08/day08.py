import ast
import fileinput

strings = [line.strip() for line in fileinput.input("input.txt") if line.strip()]

# Part 1: characters of code minus characters in memory, over all strings.
#
# 1. Each line is a double-quoted string literal using \\, \" and \xHH, the
#    same escapes Python uses, so ast.literal_eval decodes it exactly.
#    (\xHH becomes one character, which is all that matters for a count.)

print("Part 1:", sum(len(s) - len(ast.literal_eval(s)) for s in strings))

# Part 2: encode each string again; how many characters does that add?
#
# 2. Encoding wraps the string in two new quotes and puts a backslash in
#    front of every " and \ in it, so the growth is 2 + their count.

print("Part 2:", sum(2 + s.count('"') + s.count("\\") for s in strings))
