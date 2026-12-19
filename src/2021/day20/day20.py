import fileinput

text = "".join(fileinput.input("input.txt"))
algorithm_text, image_text = text.strip().split("\n\n")
algorithm = [c == "#" for c in "".join(algorithm_text.split())]
assert len(algorithm) == 512

# Part 1: enhance the infinite image twice and count the lit pixels.
#
# 1. Store only the lit pixels as a set of (row, column), plus one more fact:
#    what every pixel outside the stored region is. That "background" is
#    the catch. In the example the background stays dark, because a 3x3
#    block of all-dark pixels is index 0, and algorithm[0] is dark.
# 2. In the real input algorithm[0] is "#": after one step the whole
#    infinite background turns lit. And algorithm[511] (a 3x3 block of all
#    lit pixels) is ".", so the step after that it turns dark again. The
#    background blinks every step. That's fine for the question (after an
#    even number of steps it is dark, so the count is finite), but the
#    enhancement has to know what the background is at each step.
# 3. One step: the stored region grows by one pixel on every side (a pixel
#    one outside the region can see into it). For each pixel in the grown
#    region, read its 3x3 block row by row into a 9-bit number. Inside the
#    old region use the set; outside it, use the old background. Look the
#    number up in the algorithm.
# 4. The new background is what an all-background block turns into:
#    algorithm[0] if the background was dark, algorithm[511] if it was lit.
# 5. So an image is three things: a rectangle (the bounds), the set of lit
#    pixels inside it, and whether the background is lit. Every pixel
#    outside the rectangle is the background. When the background is lit,
#    infinitely many pixels are lit, so counting is only allowed when it is
#    dark.


def parse(image_text):
    rows = image_text.split()
    lit = {(r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == "#"}
    return lit, (0, len(rows) - 1, 0, len(rows[0]) - 1), False  # lit pixels, bounds, background lit?


def enhance(image):  # steps 3 and 4
    lit, (r0, r1, c0, c1), background = image

    def pixel(r, c):
        if r0 <= r <= r1 and c0 <= c <= c1:
            return (r, c) in lit
        return background

    new_lit = set()
    for r in range(r0 - 1, r1 + 2):
        for c in range(c0 - 1, c1 + 2):
            index = 0
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    index = index << 1 | pixel(r + dr, c + dc)
            if algorithm[index]:
                new_lit.add((r, c))
    new_background = algorithm[511] if background else algorithm[0]
    return new_lit, (r0 - 1, r1 + 1, c0 - 1, c1 + 1), new_background


def count_lit(image):
    lit, _, background = image
    assert not background, "infinitely many pixels are lit"
    return len(lit)


image = parse(image_text)
for _ in range(2):
    image = enhance(image)
print("Part 1:", count_lit(image))

# Part 2: the same, 50 times.
#
# 6. Nothing new is needed: carry on from the image after 2 steps for 48
#    more. 50 is even, so the background ends dark and the count is finite.
#    The rectangle grows to 100 + 2 * 50 = 200 pixels a side, so the last
#    step looks at 202 * 202 pixels, 9 each. All 50 steps take about 4
#    seconds in plain Python. (numpy, or scipy.ndimage.convolve with the
#    weights 256, 128, ..., 1, would do each step as one array operation.)

for _ in range(48):
    image = enhance(image)
print("Part 2:", count_lit(image))
