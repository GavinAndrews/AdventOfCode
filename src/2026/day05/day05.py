import fileinput
import re
from abc import ABC, abstractmethod

lines = [line.strip() for line in fileinput.input(files="input.txt")]


class FancyMicroWaveButton(ABC):
    """A microwave button. Subclasses define what pressing it does to the display."""

    @abstractmethod
    def press(self, value):
        """Return the displayed value after pressing this button with value on the screen."""

    @abstractmethod
    def label(self):
        """The text inside [...] on the button."""

    def __repr__(self):
        return f"[{self.label()}]"


class Append(FancyMicroWaveButton):
    def __init__(self, digits):
        self.digits = digits  # a string: its digits are added to the display

    def press(self, value):
        return int(self.digits) if value == 0 else int(str(value) + self.digits)

    def label(self):
        return self.digits


class Multiply(FancyMicroWaveButton):
    def __init__(self, factor):
        self.factor = factor

    def press(self, value):
        return value * self.factor

    def label(self):
        return f"*{self.factor}"


class Divide(FancyMicroWaveButton):
    def __init__(self, divisor):
        self.divisor = divisor

    def press(self, value):
        return value // self.divisor

    def label(self):
        return f"/{self.divisor}"


class Replace(FancyMicroWaveButton):
    def __init__(self, old, new):
        self.old = old  # strings: they replace digits in the display
        self.new = new

    def press(self, value):
        return int(str(value).replace(self.old, self.new))

    def label(self):
        return f"{self.old}->{self.new}"


class Octal(FancyMicroWaveButton):
    def press(self, value):
        return int(oct(value)[2:])  # oct(123) is '0o173'

    def label(self):
        return "oct"


class Backspace(FancyMicroWaveButton):
    def press(self, value):
        digits = str(value)[:-1]
        return int(digits) if digits else 0

    def label(self):
        return "bksp"


def parse_button(label):
    """Turn a button label (the text inside [...]) into a FancyMicroWaveButton."""
    if label == "oct":
        return Octal()
    if label == "bksp":
        return Backspace()
    if label.startswith("*"):
        return Multiply(int(label[1:]))
    if label.startswith("/"):
        return Divide(int(label[1:]))
    if "->" in label:
        old, new = label.split("->")
        return Replace(old, new)
    return Append(label)


def parse_buttons(text):
    """Every [...] in text is one button."""
    return [parse_button(label) for label in re.findall(r"\[([^\]]+)\]", text)]


def reachable(buttons, max_presses):
    """Every value that can be shown using at most max_presses presses, starting from 0."""
    values_seen = {0}
    latest = {0}
    for _ in range(max_presses):
        latest = {button.press(value) for value in latest for button in buttons}
        values_seen |= latest
    return values_seen


def reachable_any(buttons, max_value=9999):
    """Every value that can be shown using any number of presses, starting from 0.
    A press that would go above max_value (more than four digits) does nothing."""
    values_seen = {0}
    latest = {0}
    while latest:
        pressed = set()
        for value in latest:
            for button in buttons:
                result = button.press(value)
                pressed.add(result if result <= max_value else value)
        # Only numbers we haven't seen before need pressing again
        latest = pressed - values_seen
        values_seen |= latest
    return values_seen


def self_test():
    """Check against the worked example in the puzzle text."""
    example_buttons = parse_buttons("[9] [*9] [/2] [1->9] [oct] [bksp]")
    # Each reachable number with one way of reaching it, as listed in the puzzle
    expected = {
        0: "",
        1: "[9][oct][bksp]",
        2: "[9][/2][/2]",
        4: "[9][/2]",
        5: "[9][oct][/2]",
        8: "[9][*9][bksp]",
        9: "[9]",
        11: "[9][oct]",
        13: "[9][oct][oct]",
        36: "[9][/2][*9]",
        40: "[9][*9][/2]",
        49: "[9][9][/2]",
        81: "[9][*9]",
        89: "[9][*9][1->9]",
        99: "[9][9]",
        119: "[9][oct][9]",
        121: "[9][*9][oct]",
        143: "[9][9][oct]",
        729: "[9][*9][*9]",
        819: "[9][*9][9]",
        891: "[9][9][*9]",
        999: "[9][9][9]",
    }

    # Every listed sequence lands on its number
    for number, sequence in expected.items():
        value = 0
        for button in parse_buttons(sequence):
            value = button.press(value)
        assert value == number, f"{sequence} gave {value}, expected {number}"

    # Exactly these numbers are reachable, and they sum to 4268
    found = reachable(example_buttons, 3)
    assert found == set(expected), f"missing {set(expected) - found}, extra {found - set(expected)}"
    assert sum(found) == 4268, sum(found)

    # Part 2 example: any number of presses, display limited to four digits
    assert sum(reachable_any(example_buttons)) == 35332647, sum(reachable_any(example_buttons))
    print("self-test passed")


self_test()

buttons = parse_buttons(" ".join(lines))
print(buttons)

# Part 1
print(sum(reachable(buttons, 3)))

# Part 2
print(sum(reachable_any(buttons)))
