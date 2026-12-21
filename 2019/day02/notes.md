---
algorithms: intcode, virtual-machine, brute-force
puzzle: The first Intcode computer: opcodes 1 and 2 add and multiply, and 99 halts. Part 1 runs the program with noun 12 and verb 2 and reads address 0; part 2 finds the noun and verb that make it 19690720.
---

The first Intcode computer. Opcode 1 adds the numbers at the addresses given by the next two positions and stores the sum at the address in the third. Opcode 2 multiplies the same way, and 99 halts. The pointer then moves on four. Each opcode is a small `Instruction` class.

- **Part 1:** restore the "1202 program alarm" state, noun 12 at address 1 and verb 2 at address 2, then run. The answer is what is left at address 0.
- **Part 2:** try every noun and verb from 0 to 99 for the pair that leaves 19690720, and give 100 × noun + verb.

Running all 10,000 pairs shows the program is linear: for this input, each noun adds 288,000 to the output and each verb adds 1. So the page's map changes smoothly down the nouns and barely across the verbs. The search used to stop at 98 for both (`range(0, 99)`); it now goes up to 99. That made no difference here, since the answer is noun 67 and verb 18. The page also steps through the puzzle's five example programs.
