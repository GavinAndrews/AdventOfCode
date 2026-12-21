---
algorithms: closed-form, deque, simulation, number-theory
puzzle: Elves sit in a circle with a present each, and in turn each elf still playing takes all the presents of another, who leaves. Part 1 steals from the elf on the left, part 2 from the elf straight across; both want the elf left with everything.
---

- **Part 1:** each elf steals from the next one round, which is the Josephus problem with every second elf removed. Writing n = 2^m + l with l < 2^m: after l thefts there are 2^m elves left, and the next to steal, elf 2l + 1, wins. For 3,001,330 = 2^21 + 904,178 that is elf 1,808,357.
- **Part 2:** each elf steals from the one straight across. The solution simulates it with two deques, holding the two halves of the circle. The elf across from the stealer is always at the front of the second half: remove it, move the stealer to the back, and rebalance. Each theft is O(1), so 3 million elves take under a second: elf 1,407,007.

Both are checked against a slow, direct simulation for every circle of up to 200 elves. The page plots the winners and shows part 2's pattern too: with n = 3^m + l, the winner is l while l ≤ 3^m, and 2l − 3^m after that. 3,001,330 = 3^13 + 1,407,007, so it agrees.

The solution used to run at module level. It now has a `read_elves` function and a main, which also checks the puzzle's example (`test.txt`: 5 elves, won by elf 3, or elf 2 stealing across). `slow` has a trace hook for the page's small circles.
