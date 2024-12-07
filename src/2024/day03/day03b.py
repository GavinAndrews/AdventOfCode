import re
import fileinput

lines = list(fileinput.input(files="input.txt"))

in_text = "".join(lines)

on_array = [0]
matches = re.finditer(r'do\(\)', in_text)
for match in matches:
    on_array.append(match.span()[1])

off_array = []
matches = re.finditer(r'don\'t\(\)', in_text)
for match in matches:
    off_array.append(match.span()[1])

print(on_array)
print(off_array)

def is_enabled(pos):
    last_on = 0
    for i in on_array:
        if i > pos:
            break
        last_on = i

    last_off = None
    for i in off_array:
        if i > pos:
            break
        last_off = i

    # print(f"{pos} {last_on} {last_off}")

    if last_off is None:
        return True

    if last_off > last_on:
        return False

    return True



matches = re.finditer(r'mul\(\d+,\d+\)', in_text)

total = 0
for match in matches:
    pos = match.span()[0]
    if not is_enabled(pos):
        continue
    mul = match.group()
    p = mul.split("(")[1].split(")")[0].split(",")
    a = int(p[0])
    b = int(p[1])
    total += a*b

print(total)
