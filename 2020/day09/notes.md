---
algorithms: sliding-window, brute-force, deque
---

**Part 1** keeps the last 25 numbers in a `deque` and tests each new number against every pair in it, with `itertools.permutations`. The first number with no pair that sums to it is the answer. The window then slides on: `popleft` the oldest number, `append` the newest.

**Part 2** looks for a contiguous run of at least two numbers that sums to that answer. It tries every start and every length, and answers with the run's smallest plus largest number. Every number is positive, so a running sum with two pointers would find the run in one pass, but the brute force is quick enough for 1,000 numbers.

`day09.py` hard-codes the window (25) and part 2's target, so it runs only on the input. The visualisation's build works the example, with its window of 5, in the same way.
