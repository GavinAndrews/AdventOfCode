import fileinput

lines = [line.strip() for line in fileinput.input(files="input.txt")]


def shortest_pattern(s):
    """Return the shortest sequence that, repeated, produces s (allowing excess at the end).
    A '?' in s is treated as unknown and matches anything."""
    for p in range(1, len(s) + 1):
        pattern = []
        for offset in range(p):
            # Every p-th character starting at offset must be the same colour
            known = {ch for ch in s[offset::p] if ch != "?"}
            if len(known) > 1:
                break
            pattern.append(known.pop() if known else "?")
        else:
            return "".join(pattern)


total = 0
for line in lines:
    pattern = shortest_pattern(line)
    print(line, pattern, len(pattern))
    total += len(pattern)

# Part 1
print(total)

# Part 2: all lines joined into one string
merged = "".join(lines)
pattern = shortest_pattern(merged)
print(pattern)
print(len(pattern))
