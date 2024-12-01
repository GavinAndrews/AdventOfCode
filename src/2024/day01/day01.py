import fileinput

lines = list(fileinput.input(files="input.txt"))

a = []
b = []

for l in lines:
    p = l.strip().split()
    a.append(int(p[0]))
    b.append(int(p[1]))

a.sort()
b.sort()

sum = 0
for i in range(len(a)):
    lhs = a[i]
    rhs = b[i]
    diff = abs(lhs-rhs)
    #print(f"{lhs} {rhs} {diff}")
    sum += diff

print(f"Part1: {sum}")

occurrences = {}

for i in range(len(b)):
    key = b[i]
    if key in occurrences:
        occurrences[key] += 1
    else:
        occurrences[key] = 1


sim = 0
for i in range(len(a)):
    lhs = a[i]
    if lhs in occurrences:
        sim += lhs*occurrences[lhs]

print(f"Part2: {sim}")





