import fileinput
from functools import reduce

import networkx as nx

key = next(line.strip() for line in fileinput.input("input.txt") if line.strip())

# Part 1: how many squares of the 128 x 128 disk are used?
#
# 1. Row r's bits are the knot hash (2017 day 10) of "key-r": 128 bits, one
#    per square, 1 = used.
# 2. The knot hash: take the input's character codes plus 17, 31, 73, 47,
#    23 as lengths; run 64 rounds of reversing sections of a 256-element
#    circular list (moving on by length + skip each time, skip growing by
#    one); XOR each block of 16 numbers together to get 16 bytes.
#
# Part 2: how many regions of used squares (joined up, down, left, right)?
#
# 3. Make a networkx grid graph of the used squares and count its connected
#    components.


def knot_hash(text):  # step 2
    lengths = [ord(c) for c in text] + [17, 31, 73, 47, 23]
    nums, pos, skip = list(range(256)), 0, 0
    for _ in range(64):
        for length in lengths:
            idx = [(pos + i) % 256 for i in range(length)]
            vals = [nums[i] for i in idx][::-1]
            for i, v in zip(idx, vals):
                nums[i] = v
            pos += length + skip
            skip += 1
    dense = [reduce(lambda a, b: a ^ b, nums[i:i + 16]) for i in range(0, 256, 16)]
    return int.from_bytes(bytes(dense))


rows = [knot_hash(f"{key}-{r}") for r in range(128)]  # step 1
print("Part 1:", sum(row.bit_count() for row in rows))

used = {(r, c) for r, row in enumerate(rows) for c in range(128) if row >> (127 - c) & 1}
disk = nx.grid_2d_graph(128, 128).subgraph(used)  # step 3
print("Part 2:", nx.number_connected_components(disk))
