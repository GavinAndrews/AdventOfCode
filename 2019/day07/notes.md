---
algorithms: intcode, permutations, brute-force
puzzle: Five amplifiers run copies of an Intcode program, each reading a phase setting and a signal. Part 1 chains them in a row with phases 0 to 4; part 2 loops the last back to the first with phases 5 to 9; both want the highest signal.
---

Five amplifiers, A to E, each run a copy of the same Intcode program. Each reads its phase setting, then an input signal, and outputs a signal.

- **Part 1:** chain them in a row: A gets 0, and E's output goes to the thrusters. Try all 120 orders of the phases 0–4 and keep the biggest signal.
- **Part 2:** E's output loops back to A, and the phases are 5–9. Each `Machine` keeps its memory and pauses when it needs input (`run_to_halt_or_io`, suspending on input). So the five run like coroutines, passing the signal round, until E halts. For this input the best order goes round 10 times.

`amplifiers()` and `feedback()` are the two parts. The main now checks the puzzle's five example programs first: `test.txt` to `test5.txt`, three for part 1 and two for part 2. All 11 tests in `day07Test.py` pass.
