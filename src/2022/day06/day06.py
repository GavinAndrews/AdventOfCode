import fileinput

lines = list(fileinput.input(files="input.txt"))

s = lines[0].strip()


# s = "bvwbjplbgvbhsrlpgdmjqwftvncz"

def check_unique(s):
    found = set()
    for c in s:
        if c in found:
            return False
        found.add(c)
    return True


n = 14


def solve(n):
    for i in range(n - 1, len(s)):
        s2 = s[i - (n - 1):i + 1]
        if check_unique(s2):
            return i + 1
    return None


def part_1():
    return solve(4)


def part_2():
    return solve(14)


print(part_1())
print(part_2())
