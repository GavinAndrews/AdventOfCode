---
algorithms: grid, parsing
puzzle: An image arrives as layers of 25 × 6 digits. Part 1 checks it by multiplying the 1s and 2s on the layer with fewest 0s; part 2 stacks the layers, with 2 transparent, to show a message.
---

The image is one long run of digits: layer after layer of 25 × 6 pixels.

- **Part 1:** slice the digits into layers. On the layer with the fewest 0s, multiply the count of 1s by the count of 2s.
- **Part 2:** stack the layers with the first in front. Each pixel takes the first digit along its column of layers that isn't 2 (transparent): 0 black, 1 white. The letters are 4 pixels wide and 5 columns apart. The solution reads them from a small table of their shapes; the table holds only the letters this input uses.

The page shows the picture filling in layer by layer: 150 pixels, all decided well before the hundredth layer. Below it are the layers themselves, and a chart of how many 0s each has. It also runs the puzzle's two small examples.
