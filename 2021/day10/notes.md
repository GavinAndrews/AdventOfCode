---
algorithms: stack
---

Push each opening bracket and pop on a closing one.

- A closing bracket that doesn't match the top of the stack makes the line corrupted, and part 1 scores that character.
- In part 2, an incomplete line's leftover stack, reversed, is exactly the completion string, scored in base 5.
