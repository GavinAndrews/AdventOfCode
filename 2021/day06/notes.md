---
algorithms: counting-not-listing
puzzle: Lanternfish timers count down, and a fish at 0 resets to 6 and spawns a new one at 8. Part 1 counts the fish after 80 days, part 2 after 256.
---

Fish with the same timer behave alike, so keep nine counts, one per timer value, instead of a list of fish. Each day the counts shift down one; the fish at 0 go back to 6 and add as many new fish at 8. 256 days is just 256 shifts.
