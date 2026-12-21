---
algorithms: bfs, polynomial, input-structure
puzzle: An elf walks one step at a time on a garden map of plots and rocks. Part 1 counts the plots reachable in exactly 64 steps; part 2 tiles the map endlessly and asks the same for 26,501,365 steps.
---

Part 1: BFS from `S`. A plot is reachable in exactly 64 steps when its distance is at most 64 and even.

Part 2 tiles the map infinitely over 26,501,365 steps. That is `65 + 202300 * 131`, and the input has clear lines through `S` and round the edges, so the count grows quadratically in the number of whole map widths. Count after 65, 196 and 327 steps on a repeating BFS, then fit and extrapolate the quadratic. The original fitted it with numpy's floating-point solver. The visualisation's build redoes the fit exactly.
