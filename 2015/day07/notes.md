---
algorithms: recursion, memoisation, topological-sort, bit-manipulation
puzzle: A circuit of wires carries 16-bit signals through AND, OR, NOT and shift gates, each wire defined in terms of others. Part 1 asks for the signal on wire a; part 2 feeds that value into wire b, resets everything else, and asks for a again.
---

Written in Python. Each line defines one wire as a number, another wire, or a 16-bit gate on wires: AND, OR, NOT, LSHIFT and RSHIFT.

1. Store each wire's tokens by name.
2. Work out a wire by working out what it depends on first, recursively, with `functools.cache` remembering every wire's value. Shared parts of the circuit would make the work blow up without the cache.
3. Signals are 16-bit, so NOT and LSHIFT are masked with 0xFFFF.
4. Part 2 replaces b's definition with part 1's signal on a and starts a fresh cache. `day07.py` now builds the cached function inside `circuit(wires)`, so each part gets its own.

- **Part 1:** wire a carries 3,176.
- **Part 2:** with b overridden, 14,710. 317 of the 339 wires change.

The circuit is 209 gates deep but never more than 5 wide: nearly a single chain. The puzzle's example circuit is now in `test.txt`, and `day07.py` checks all eight of its signals. The example has no wire a, so the page adds one wire, `out`, to join it up.
