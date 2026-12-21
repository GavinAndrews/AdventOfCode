---
algorithms: chinese-remainder, modular-arithmetic, number-theory
puzzle: Buses with IDs leave at multiples of their IDs. Part 1 wants the earliest bus after a given time; part 2 the earliest time at which each bus leaves at its offset in the list.
---

**Part 1:** bus `b` leaves at every multiple of `b`, so after arriving at `T` the wait for it is `(-T) mod b`. The answer is the shortest wait times its bus.

**Part 2:** the bus at position `i` must leave at `t + i`, so `t ≡ -i (mod b)` for every bus. That is the Chinese remainder theorem, and the IDs are prime, so a solution exists. The solution builds it one bus at a time:

1. Once `t ≡ r (mod M)` suits the buses so far, with `M` the product of their IDs, every time that suits them is `r + M·k`.
2. The next bus needs `r + M·k ≡ -i (mod b)`, so `k = (-i - r) · M⁻¹ mod b`, with the inverse from `pow(M, -1, b)`.
3. Set `r += M·k` and `M *= b`.

Each bus is one modular inverse, with no search, and after the last bus `r` is the earliest time. The file also checks the five examples from the puzzle.
