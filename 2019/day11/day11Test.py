import os
import unittest

import day11

HERE = os.path.dirname(os.path.abspath(__file__))
INPUT = os.path.join(HERE, "input.txt")


class Day11Test(unittest.TestCase):
    # The puzzle gives no Intcode example for the robot, so these check the
    # real run against the recorded answers.

    def test_part1_panels_painted(self):
        self.assertEqual(2392, len(day11.part(INPUT, 0)))

    def test_part2_identifier(self):
        picture = day11.render(day11.part(INPUT, 1)).split("\n")
        self.assertEqual(6, len(picture))  # letters are six panels tall
        trail = []
        day11.part(INPUT, 1, trail)
        self.assertEqual(248, len(trail))  # EGBHLEUE, read off the drawing


if __name__ == '__main__':
    unittest.main()
