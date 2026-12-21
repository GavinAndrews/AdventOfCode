---
algorithms: expression-evaluation, trees, recursive-descent
puzzle: Monkeys yell numbers or the results of sums on other monkeys' numbers. Part 1 wants the root monkey's number; part 2 finds what you, humn, must yell so that root's two numbers are equal.
---

The monkeys form an expression tree. Part 1 evaluates it from `root`. The original solutions hand the whole system to z3 as integer constraints, for both parts.

Without a solver, part 2 works like this: `humn` is a leaf on exactly one path down from `root`, and every other branch is a fixed number. Start at `root` with "both sides must be equal" and walk down that path, undoing each operation in turn.
