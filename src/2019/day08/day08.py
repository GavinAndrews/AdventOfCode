import fileinput

digits = "".join(fileinput.input("input.txt")).strip()
WIDTH, HEIGHT = 25, 6

# Part 1: on the layer with the fewest 0 digits, the number of 1s times the
# number of 2s.
#
# 1. The image data is a run of 25 x 6 layers, one after another.
#
# Part 2: the message the decoded image shows.
#
# 2. Each pixel is the first layer's digit that isn't 2 (transparent):
#    0 is black, 1 white.
# 3. Print the picture, and read it with a table of the letter shapes
#    (4 wide, 6 tall, 5 columns apart). The table only holds the letters
#    this input uses; any other shape reads as "?".

FONT = {
    "A": ".##./#..#/#..#/####/#..#/#..#",
    "B": "###./#..#/###./#..#/#..#/###.",
    "J": "..##/...#/...#/...#/#..#/.##.",
    "Z": "####/...#/..#./.#../#.../####",
}
SHAPES = {v: k for k, v in FONT.items()}

size = WIDTH * HEIGHT
layers = [digits[i:i + size] for i in range(0, len(digits), size)]  # step 1
fewest_zeros = min(layers, key=lambda layer: layer.count("0"))
print("Part 1:", fewest_zeros.count("1") * fewest_zeros.count("2"))

image = [next(layer[i] for layer in layers if layer[i] != "2") for i in range(size)]  # step 2
rows = ["".join("#" if image[r * WIDTH + c] == "1" else "." for c in range(WIDTH)) for r in range(HEIGHT)]
print("\n".join(r.replace(".", " ") for r in rows))
print("Part 2:", "".join(SHAPES.get("/".join(r[i:i + 4] for r in rows), "?") for i in range(0, WIDTH, 5)))  # step 3
