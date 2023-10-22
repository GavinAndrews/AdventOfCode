import unittest
import day03


class MyTestCase(unittest.TestCase):

    def test_example1(self):
        lines = ["R75, D30, R83, U83, L12, D49, R71, U7, L72", "U62, R66, U55, R34, D71, R55, D58, R83"]
        self.assertEqual(day03.solve(lines), 159)

    def test_example2(self):
        lines = ["R98, U47, R26, D63, R33, U87, L62, D20, R33, U53, R51",
                 "U98, R91, D20, R16, D67, R40, U7, R15, U6, R7"]
        self.assertEqual(day03.solve(lines), 135)

    def test_example3(self):
        lines = ["R75, D30, R83, U83, L12, D49, R71, U7, L72",
                 "U62, R66, U55, R34, D71, R55, D58, R83"]
        self.assertEqual(day03.solve(lines, part=2), 610)

    def test_example4(self):
        lines = ["R98, U47, R26, D63, R33, U87, L62, D20, R33, U53, R51",
                 "U98, R91, D20, R16, D67, R40, U7, R15, U6, R7"]
        self.assertEqual(day03.solve(lines, part=2), 410)


if __name__ == '__main__':
    unittest.main()
