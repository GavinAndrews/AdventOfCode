---
algorithms: intervals
puzzle: An almanac maps seeds through seven ranges of conversions to locations. Part 1 wants the lowest location for a list of seeds; part 2 reads the seeds as huge ranges.
---

Each map moves the numbers in a source range by a fixed offset, and leaves the rest alone. Part 1 pushes each seed through the maps in order.

Part 2's seeds are ranges of billions, so push whole ranges through instead. A map line cuts a range into the part it covers, which moves, and up to two leftover pieces, which go on to the map's other lines. The answer is the lowest start of the final ranges.
