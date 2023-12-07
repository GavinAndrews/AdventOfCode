import fileinput
import re

distances = None
times = None

lines = list(fileinput.input(files="input2.txt"))
for l in lines:
    parts = l.strip().split(":")
    parts3 = re.split(" +", parts[1].strip())
    parts2 = list(map(lambda i : int(i), parts3))
    if parts[0] == "Time":
        times = parts2
    else:
        distances = parts2

print(times)
print(distances)

product = 1

for i in range(0, len(times)):
    t = times[i]
    d = distances[i]

    ways = 0
    for p in range(0, t):
        x = p*p - t*p + d;
        #print(f"{t} {d} : {p} {x}")
        if x<0:
            ways += 1
    #print(f"ways {ways}")
    product *= ways

print(f"Product {product}")


