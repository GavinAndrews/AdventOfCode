import fileinput

import numpy as np

buyers = np.array([int(line) for line in fileinput.input("input.txt") if line.strip()], dtype=np.int64)

# Part 1: the sum of every buyer's 2000th secret number.
#
# 1. Each step: mix in secret * 64, then secret // 32, then secret * 2048,
#    pruning to 24 bits each time (mix = XOR, prune = mod 2^24). numpy
#    does all buyers at once, a step at a time.
#
# Part 2: the most bananas from one sequence of four price changes: each
# buyer sells at the first time those four changes happen in a row.
#
# 2. A price is a secret's last digit. Code each run of four changes
#    (each -9..9) as one number in 0..19^4 - 1.
# 3. For every buyer, keep only the first time each code appears
#    (np.unique gives the first index), add that price into a total per
#    code, and take the largest total.

MASK = (1 << 24) - 1
secrets = [buyers]
s = buyers
for _ in range(2000):  # step 1
    s = (s ^ (s << 6)) & MASK
    s = (s ^ (s >> 5)) & MASK
    s = (s ^ (s << 11)) & MASK
    secrets.append(s)
secrets = np.stack(secrets, axis=1)  # buyer x 2001
print("Part 1:", int(secrets[:, -1].sum()))

prices = secrets % 10
diff = np.diff(prices, axis=1) + 9  # step 2: 0..18
codes = ((diff[:, :-3] * 19 + diff[:, 1:-2]) * 19 + diff[:, 2:-1]) * 19 + diff[:, 3:]
totals = np.zeros(19 ** 4, dtype=np.int64)
for b in range(len(buyers)):  # step 3
    seen, first = np.unique(codes[b], return_index=True)
    totals[seen] += prices[b, first + 4]
print("Part 2:", int(totals.max()))
