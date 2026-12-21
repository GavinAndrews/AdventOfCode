---
algorithms: sorting, hash-map, parsing
puzzle: Records show when each guard's shift begins and when they fall asleep and wake in the midnight hour. Strategy 1 takes the guard asleep longest and their sleepiest minute; strategy 2 the guard and minute most often asleep together; each answer is guard ID × minute.
---

The records come shuffled, but their timestamps (`[1518-11-01 00:05]`) sort correctly as text, so sorting the lines puts them in time order. A walk through them then tracks the current guard. A "falls asleep" at minute *a* followed by a "wakes up" at minute *b* adds one to that guard's count for each minute from *a* to *b* − 1.

- **Strategy 1:** the guard with the most minutes asleep in total, times the minute that guard is most often asleep.
- **Strategy 2:** the guard and minute with the highest count of all, multiplied together.

The solution used to run at module level. It now has `read_records`, `sleep_minutes`, `part1` and `part2` functions, and the main checks the puzzle's example (`test.txt`: 240 and 4455) first.
