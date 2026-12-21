---
algorithms: permutations, brute-force
puzzle: Seven-segment displays have their wires scrambled. Part 1 counts the output digits 1, 4, 7 and 8, recognisable by length; part 2 decodes every display and adds up the outputs.
---

Part 1 only counts the digits with unique segment counts: 1, 4, 7 and 8.

Part 2 tries all 5,040 wirings of the seven segments. Each wiring is keyed by the ten patterns it would produce, so every display's patterns look up their wiring directly, and decoding the output is then a table lookup.
