import re
import fileinput

lines = list(fileinput.input(files="input.txt"))

in_text = "".join(lines)

muls = re.findall(r'mul\(\d+,\d+\)', in_text)

total = 0
for mul in muls:
    p = mul.split("(")[1].split(")")[0].split(",")
    a = int(p[0])
    b = int(p[1])
    total += a*b

print(total)
