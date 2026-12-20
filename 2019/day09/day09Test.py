import os
import unittest
import itertools

import day09


def read_input():
    """The puzzle input, read from input.txt next to this file."""
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "input.txt")) as f:
        return [int(x) for x in f.read().split(",")]


class MyTestCase(unittest.TestCase):

    def test_something1(self):
        memory = [109, 1, 204, -1, 1001, 100, 1, 100, 1008, 100, 16, 101, 1006, 101, 0, 99]
        rc = day09.run_program(memory, input_values=[], debug=True)
        self.assertEqual(109, rc)

    def test_something2(self):
        memory = [1102, 34915192, 34915192, 7, 4, 7, 99, 0]
        rc = day09.run_program(memory, input_values=[], return_memory=False, debug=True)
        self.assertEqual(1219070632396864, rc)

    def test_something3(self):
        memory = [104, 1125899906842624, 99]
        rc = day09.run_program(memory, input_values=[], return_memory=False, debug=False)
        self.assertEqual(1125899906842624, rc)


    def test_something4(self):
        memory = read_input()
        rc = day09.run_program(memory, input_values=[1], return_memory=False, debug=False)
        self.assertEqual(3601950151, rc)


    def test_something5(self):
        memory = read_input()
        rc = day09.run_program(memory, input_values=[2], return_memory=False, debug=False)
        self.assertEqual(64236, rc)


if __name__ == '__main__':
    unittest.main()
