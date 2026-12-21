---
algorithms: cellular-automaton, bit-manipulation, sets, cycle-detection, closed-form
puzzle: A row of pots, endless both ways, changes each generation by rules on each pot and its two neighbours on each side. Part 1 adds up the numbers of the pots with plants after 20 generations; part 2 after fifty billion.
---

A one-dimensional cellular automaton. Each pot's next state depends on the five pots centred on it.

- The row is kept as a set of pot numbers with plants, so it can grow in either direction.
- Only the rules that produce a plant are kept, each as a 5-bit number. A window slides along the row, shifting in one pot at a time.

- **Part 1:** run 20 generations and sum the pot numbers holding plants.
- **Part 2:** fifty billion generations is far too many to run. But the plants soon settle into a fixed shape that just slides along, here one pot per generation, from generation 159. Once the shape (the pot numbers less the first) is unchanged from the previous generation, every later generation adds step × plants to the sum. So the answer is the current sum plus (50,000,000,000 − generation) × step × plants.

The main now checks the puzzle's example (`test.txt`: 325) before printing the answers.
