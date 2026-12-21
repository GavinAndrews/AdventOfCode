---
algorithms: simulation, grid, stack, flood-fill
puzzle: Sand falls from a source into a cave of rock paths and comes to rest. Part 1 counts the grains that rest before sand falls into the abyss; part 2 adds a floor and counts until the source is blocked.
---

Draw the rock paths into a set of squares. Each grain falls from `(500, 0)`: down if it can, else down-left, else down-right, and otherwise it comes to rest.

**Part 1** drops grains until one falls past the lowest rock. Each grain follows the previous grain's path as far as the square that grain filled. So the path is kept on a stack: a new grain starts from the top of it, and a grain that comes to rest is popped. Every square is pushed and popped about once.

**Part 2** adds a floor two below the lowest rock, and the sand piles up until it blocks the source. The pile then holds exactly the squares sand can reach, so nothing is simulated. Row by row, a square is reachable if it isn't rock and one of the three squares above it was reachable. The answer is the total. That is a flood fill shaped like a triangle with the rock cut out.
