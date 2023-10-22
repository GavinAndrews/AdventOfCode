import unittest
import day01 as day

class MyTestCase(unittest.TestCase):

    def test_something3(self):
        self.assertEqual(day.calculateFuelPart1(12), 2)
        self.assertEqual(day.calculateFuelPart1(14), 2)
        self.assertEqual(day.calculateFuelPart1(1969), 654)
        self.assertEqual(day.calculateFuelPart1(100756), 33583)

    def test_something(self):
        value = day.part1(day.INPUT_FILE)
        self.assertEqual(value, 3403509)

    def test_something4(self):
        self.assertEqual(day.calculateFuelPart2(14), 2)
        self.assertEqual(day.calculateFuelPart2(1969), 966)
        self.assertEqual(day.calculateFuelPart2(100756), 50346)

    def test_something2(self):
        value = day.part2(day.INPUT_FILE)
        self.assertEqual(value, 5102369)

if __name__ == '__main__':
    unittest.main()
