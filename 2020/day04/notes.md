---
algorithms: parsing, regex, hash-map
puzzle: Passports are sets of key:value fields separated by blank lines. Part 1 counts those with all seven required fields; part 2 also checks each field's value.
---

Passports are separated by blank lines, and a generator joins each one's lines into a single string. Each passport is read into a dictionary of `key:value` fields.

- **Part 1:** counts the passports with all seven required fields (`cid` is optional).
- **Part 2:** also checks every value. The three years must be four digits within their ranges, and the height must be in cm or in, each with its own range. The hair colour is matched with `^#[0-9a-f]{6}$`, the eye colour must be one of seven, and the passport ID with `^[0-9]{9}$`.

`solve(part)` runs the same checks for both parts and, for part 1, ignores the invalid values.

`test.txt` is the puzzle's first example. `test2.txt` and `test3.txt` (added from the puzzle text) are its four valid and four invalid passports for part 2.
