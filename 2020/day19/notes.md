---
algorithms: regex, grammar, recursive-descent, input-structure
puzzle: Rules for valid messages refer to one another, and a list of messages is checked against rule 0. Part 1 counts the matches; part 2 changes two rules so they loop, and counts again.
---

The rules are a grammar, and the solution compiles it into one regular expression: recursively substitute each rule into rule 0, turning alternatives into `|` groups.

In part 2, rules 8 and 11 loop (`8: 42 | 42 8`, `11: 42 31 | 42 11 31`), which no regular expression can express exactly. The solution unrolls them to a fixed depth of 20, which is enough because the messages are finite. On the real input that makes a pattern of about 60,000 characters, and Python's `re` copes.

The structure underneath: rule 0 is `8 11`, and rules 42 and 31 each match 128 fixed strings of length 8. So a valid part 2 message is `m` chunks of 42 then `n` chunks of 31, with `m > n >= 1`. The visualisation checks every message that way.
