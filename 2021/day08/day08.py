import fileinput
import itertools

lit_segments = ["abcefg", "cf", "acdeg", "acdfg", "bcdf", "abdfg", "abdefg", "acf", "abcdefg", "abcdfg"]

reverse_segments = {}
for i, s in enumerate(lit_segments):
    reverse_segments[s] = i


parts = list()
#lines = list(fileinput.input(files="test2.txt"))
lines = list(fileinput.input(files="input.txt"))
for l in lines:
    bits = list(map(lambda c: c.strip().split(" "), l.strip().split("|")))
    bits[0] = list(map(lambda b : "".join(sorted(b)), bits[0]))
    bits[0] = sorted(bits[0])
    bits[1] = list(map(lambda b : "".join(sorted(b)), bits[1]))
    parts.append(bits)


def is_simple(s):
    return (len(s) == len(lit_segments[1])) or (len(s) == len(lit_segments[4])) or (len(s) == len(lit_segments[7])) or (
                len(s) == len(lit_segments[8]))


count = 0
for p in parts:
    p1 = p[1]
    for q in p1:
        if is_simple(q):
            count += 1

print(f"Part1: Count: {count}")

all_perms = {}
for p in itertools.permutations("abcdefg", 7):
    reverse_map = {}
    map = {}
    for i, letter in enumerate(p):
        map["abcdefg"[i]] = letter
        reverse_map[letter] = "abcdefg"[i]
    translated_segments = list()
    for s in lit_segments:
        t = ""
        for c in s:
            t += map[c]
        translated_segments.append("".join(sorted(t)))
    signature = "|".join(sorted(translated_segments))
    all_perms[signature] = reverse_map

total = 0
for p in parts:
    p0 = "|".join(p[0])
    applicable_map = all_perms[p0]
    v = 0
    for d in p[1]:
        td = ""
        for c in d:
            td += applicable_map[c]
        seg = "".join(sorted(td))
        v *= 10
        v += int(reverse_segments[seg])
    #print(v)
    total += v

print(f"Part2: Total: {total}")
