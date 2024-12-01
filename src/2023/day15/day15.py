with open("input.txt") as f:
    ls = f.read().strip().split("\n")

parts = ls[0].split(",")

def checksum(s):
    sum = 0
    for c in s:
        sum += ord(c)
        sum *= 17
        sum = sum % 256
    return sum


total = 0
for p in parts:
    total += checksum(p)

print(total)