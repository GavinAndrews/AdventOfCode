import unittest
from src.day06 import day06 as day06


class MyTestCase(unittest.TestCase):

    def test_part1test1(self):
        rc = day06.part1("example.txt")
        self.assertEqual(rc, 42)

    def test_part1(self):
        rc = day06.part1()
        self.assertEqual(rc, 162816)

    def test_part2test1(self):
        rc = day06.part2("example2.txt")
        self.assertEqual(rc, 4)

    def test_part2(self):
        rc = day06.part2()
        self.assertEqual(rc, 304)


if __name__ == '__main__':
    unittest.main()
