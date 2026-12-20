import fileinput

disk_map = "".join(fileinput.input("input.txt")).strip()

# Part 1: compact the disk one block at a time (moving the last block into
# the first gap, repeatedly) and give the checksum: sum of position x file
# ID over all blocks.
#
# 1. Expand the map into a list of blocks (file ID, or None for free), then
#    move blocks with two pointers: the first gap from the left and the last
#    file block from the right, until they meet.
#
# Part 2: move whole files instead, each once, in decreasing file ID order,
# into the leftmost gap that fits it (and only leftwards).
#
# 2. Keep files and gaps as (start, length) spans. For each file from the
#    highest ID down, find the first gap to its left that is long enough;
#    move the file there and shrink the gap. The space it leaves behind can
#    be ignored: every file still to move has a lower ID, so it starts to
#    the left of that space and may only move further left.

blocks, files, gaps, pos = [], [], [], 0
for i, ch in enumerate(map(int, disk_map)):
    if i % 2 == 0:
        files.append([pos, ch])
        blocks += [i // 2] * ch
    else:
        gaps.append([pos, ch])
        blocks += [None] * ch
    pos += ch

b = blocks[:]  # step 1
left, right = 0, len(b) - 1
while True:
    while left < len(b) and b[left] is not None:
        left += 1
    while right >= 0 and b[right] is None:
        right -= 1
    if left >= right:
        break
    b[left], b[right] = b[right], None
print("Part 1:", sum(i * f for i, f in enumerate(b) if f is not None))

for fid in range(len(files) - 1, -1, -1):  # step 2
    start, length = files[fid]
    for gap in gaps:
        if gap[0] >= start:
            break
        if gap[1] >= length:
            files[fid][0] = gap[0]
            gap[0] += length
            gap[1] -= length
            break
print("Part 2:", sum(fid * (start + k) for fid, (start, length) in enumerate(files) for k in range(length)))
