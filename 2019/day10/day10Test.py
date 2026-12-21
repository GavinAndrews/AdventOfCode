import unittest

from day10 import part1


class MyTestCase(unittest.TestCase):

    def test_something1(self):
        x, y, score = part1("test.txt")
        self.assertEqual(3, x)
        self.assertEqual(4, y)
        self.assertEqual(8, score)

    def test_something2(self):
        x, y, score = part1("test2.txt")
        self.assertEqual(5, x)
        self.assertEqual(8, y)
        self.assertEqual(33, score)

    def test_something3(self):
        x, y, score = part1("test3.txt")
        self.assertEqual(1, x)
        self.assertEqual(2, y)
        self.assertEqual(35, score)

    def test_something4(self):
        x, y, score = part1("test4.txt")
        self.assertEqual(6, x)
        self.assertEqual(3, y)
        self.assertEqual(41, score)

    def test_something5(self):
        x, y, score = part1("test5.txt")
        self.assertEqual(11, x)
        self.assertEqual(13, y)
        self.assertEqual(210, score)

    def test_something6(self):
        x, y, score = part1("input.txt")
        self.assertEqual(17, x)
        self.assertEqual(22, y)
        self.assertEqual(276, score)


if __name__ == '__main__':
    unittest.main()
