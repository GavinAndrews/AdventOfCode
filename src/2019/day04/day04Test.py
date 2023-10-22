import unittest
import day04


class MyTestCase(unittest.TestCase):

    def test_example1(self):
        self.assertEqual(day04.check(111111), 111111)

    def test_example2(self):
        with self.assertRaises(ValueError):
            day04.check(223450)

    def test_example3(self):
        with self.assertRaises(ValueError):
            day04.check(123789)

    def test_example4(self):
        self.assertEqual(day04.check(112233,2),112233)

    def test_example5(self):
        with self.assertRaises(ValueError):
            day04.check(123444,2)

    def test_example6(self):
        self.assertEqual(day04.check(111122,2), 111122)


if __name__ == '__main__':
    unittest.main()
