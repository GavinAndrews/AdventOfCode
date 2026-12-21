---
algorithms: intcode, reverse-engineering
puzzle: An Intcode springdroid walks along the hull, jumping holes by a springscript of AND, OR and NOT over its sensors. Part 1 writes a WALK program that crosses safely; part 2 a RUN program with longer sensor range; both report the hull damage.
---

The Intcode program is a springdroid crossing a hull with holes in it. It takes a springscript program: up to 15 AND, OR and NOT instructions over the sensors (A is ground 1 tile ahead, B 2 tiles, and so on) and two writable registers, T and J. The droid jumps, landing 4 tiles on, if J ends true. The answer is the hull damage the program reports once the droid gets across.

The programs were worked out by hand:

- **Part 1 (WALK, sensors A to D):** `NOT C J, AND D J, NOT A T, OR T J`. This is (no ground at C and ground at D) or no ground at A. In `day21.py` it is a comment; `part1()` sends the RUN program.
- **Part 2 (RUN, sensors A to I):** jump if there is a hole in A, B or C and ground at D, and also either E (step on after landing) or H (jump again from D) is ground. The 15 instructions are in `part1()`.

The real hulls are inside the Intcode, so the visualisation makes up hulls for the example. It keeps ones where the WALK program falls in and the RUN program gets across, and steps the droid along them, evaluating the springscript at each tile. Its build also runs both programs on the real Intcode and checks the two answers.
