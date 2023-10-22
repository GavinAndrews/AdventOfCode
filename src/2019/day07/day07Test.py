import unittest
import itertools

import day07


class MyTestCase(unittest.TestCase):

    def test_something1(self):
        memory = [3, 15, 3, 16, 1002, 16, 10, 16, 1, 16, 15, 15, 4, 15, 99, 0, 0]
        rc = day07.run_program(memory, input_values=[4, 0])
        self.assertEqual(rc, 3)

    def test_something2(self):
        memory = [3, 15, 3, 16, 1002, 16, 10, 16, 1, 16, 15, 15, 4, 15, 99, 0, 0]
        gain = 0
        phases = [4, 3, 2, 1, 0]
        for p in phases:
            gain = day07.run_program(memory.copy(), input_values=[p, gain], return_memory=False)
        self.assertEqual(gain, 43210)

    def test_something3(self):
        memory = [3, 23, 3, 24, 1002, 24, 10, 24, 1002, 23, -1, 23, 101, 5, 23, 23, 1, 24, 23, 23, 4, 23, 99, 0, 0]
        gain = 0
        phases = [0, 1, 2, 3, 4]
        for p in phases:
            gain = day07.run_program(memory.copy(), input_values=[p, gain], return_memory=False)
        self.assertEqual(54321, gain)

    def calculate_amplifiers(self, memory, phases):
        gain = 0
        for p in phases:
            gain = day07.run_program(memory.copy(), input_values=[p, gain], return_memory=False)
        return gain

    def test_something4(self):
        memory = [3, 31, 3, 32, 1002, 32, 10, 32, 1001, 31, -2, 31, 1007, 31, 0, 33, 1002, 33, 7, 33, 1, 33, 31, 31, 1,
                  32, 31, 31, 4, 31, 99, 0, 0, 0]
        phases = [1, 0, 4, 3, 2]
        gain = self.calculate_amplifiers(memory, phases)
        self.assertEqual(65210, gain)

    def test_something5(self):
        memory = [3, 31, 3, 32, 1002, 32, 10, 32, 1001, 31, -2, 31, 1007, 31, 0, 33, 1002, 33, 7, 33, 1, 33, 31, 31, 1,
                  32, 31, 31, 4, 31, 99, 0, 0, 0]
        max_gain = None
        best_phases = None
        for p in itertools.permutations([0, 1, 2, 3, 4], 5):
            phases = list(p)
            gain = self.calculate_amplifiers(memory, phases)
            if max_gain is None or gain > max_gain:
                max_gain = gain
                best_phases = phases
        print(max_gain, best_phases)
        self.assertEqual(65210, max_gain)
        self.assertEqual([1, 0, 4, 3, 2], best_phases)

    def test_something6(self):
        memory = [3, 8, 1001, 8, 10, 8, 105, 1, 0, 0, 21, 38, 59, 84, 97, 110, 191, 272, 353, 434, 99999, 3, 9, 1002, 9,
                  2, 9, 101, 4, 9, 9, 1002, 9, 2, 9, 4, 9, 99, 3, 9, 102, 5, 9, 9, 1001, 9, 3, 9, 1002, 9, 5, 9, 101, 5,
                  9, 9, 4, 9, 99, 3, 9, 102, 5, 9, 9, 101, 5, 9, 9, 1002, 9, 3, 9, 101, 2, 9, 9, 1002, 9, 4, 9, 4, 9,
                  99, 3, 9, 101, 3, 9, 9, 1002, 9, 3, 9, 4, 9, 99, 3, 9, 102, 5, 9, 9, 1001, 9, 3, 9, 4, 9, 99, 3, 9,
                  101, 2, 9, 9, 4, 9, 3, 9, 102, 2, 9, 9, 4, 9, 3, 9, 101, 1, 9, 9, 4, 9, 3, 9, 1002, 9, 2, 9, 4, 9, 3,
                  9, 1002, 9, 2, 9, 4, 9, 3, 9, 101, 2, 9, 9, 4, 9, 3, 9, 1001, 9, 2, 9, 4, 9, 3, 9, 102, 2, 9, 9, 4, 9,
                  3, 9, 101, 2, 9, 9, 4, 9, 3, 9, 1002, 9, 2, 9, 4, 9, 99, 3, 9, 1002, 9, 2, 9, 4, 9, 3, 9, 1002, 9, 2,
                  9, 4, 9, 3, 9, 1002, 9, 2, 9, 4, 9, 3, 9, 101, 1, 9, 9, 4, 9, 3, 9, 1002, 9, 2, 9, 4, 9, 3, 9, 101, 1,
                  9, 9, 4, 9, 3, 9, 101, 2, 9, 9, 4, 9, 3, 9, 1001, 9, 1, 9, 4, 9, 3, 9, 1001, 9, 1, 9, 4, 9, 3, 9,
                  1001, 9, 2, 9, 4, 9, 99, 3, 9, 1001, 9, 2, 9, 4, 9, 3, 9, 1002, 9, 2, 9, 4, 9, 3, 9, 102, 2, 9, 9, 4,
                  9, 3, 9, 1002, 9, 2, 9, 4, 9, 3, 9, 1001, 9, 2, 9, 4, 9, 3, 9, 1001, 9, 2, 9, 4, 9, 3, 9, 1001, 9, 1,
                  9, 4, 9, 3, 9, 1002, 9, 2, 9, 4, 9, 3, 9, 102, 2, 9, 9, 4, 9, 3, 9, 1002, 9, 2, 9, 4, 9, 99, 3, 9,
                  101, 2, 9, 9, 4, 9, 3, 9, 101, 1, 9, 9, 4, 9, 3, 9, 102, 2, 9, 9, 4, 9, 3, 9, 101, 1, 9, 9, 4, 9, 3,
                  9, 101, 2, 9, 9, 4, 9, 3, 9, 101, 1, 9, 9, 4, 9, 3, 9, 102, 2, 9, 9, 4, 9, 3, 9, 1001, 9, 2, 9, 4, 9,
                  3, 9, 1002, 9, 2, 9, 4, 9, 3, 9, 1002, 9, 2, 9, 4, 9, 99, 3, 9, 1001, 9, 1, 9, 4, 9, 3, 9, 102, 2, 9,
                  9, 4, 9, 3, 9, 102, 2, 9, 9, 4, 9, 3, 9, 1001, 9, 2, 9, 4, 9, 3, 9, 101, 1, 9, 9, 4, 9, 3, 9, 1002, 9,
                  2, 9, 4, 9, 3, 9, 1001, 9, 1, 9, 4, 9, 3, 9, 102, 2, 9, 9, 4, 9, 3, 9, 1001, 9, 2, 9, 4, 9, 3, 9, 101,
                  1, 9, 9, 4, 9, 99]
        max_gain = None
        best_phases = None
        for p in itertools.permutations([0, 1, 2, 3, 4], 5):
            phases = list(p)
            gain = self.calculate_amplifiers(memory, phases)
            if max_gain is None or gain > max_gain:
                max_gain = gain
                best_phases = phases
        print(max_gain, best_phases)
        self.assertEqual(338603, max_gain)
        self.assertEqual([3, 0, 2, 1, 4], best_phases)


    def calculate_feedback(self, memory, phases):
        m1 = day07.Machine(list(memory), return_memory=False, name="M1")
        m2 = day07.Machine(list(memory), return_memory=False, name="M2")
        m3 = day07.Machine(list(memory), return_memory=False, name="M3")
        m4 = day07.Machine(list(memory), return_memory=False, name="M4")
        m5 = day07.Machine(list(memory), return_memory=False, name="M5")
        m1.run_to_halt_or_io(input_values=[phases[0]])
        m2.run_to_halt_or_io(input_values=[phases[1]])
        m3.run_to_halt_or_io(input_values=[phases[2]])
        m4.run_to_halt_or_io(input_values=[phases[3]])
        m5.run_to_halt_or_io(input_values=[phases[4]])
        value5 = 0
        while True:
            value1 = m1.run_to_halt_or_io(input_values=[value5])
            value2 = m2.run_to_halt_or_io(input_values=[value1])
            value3 = m3.run_to_halt_or_io(input_values=[value2])
            value4 = m4.run_to_halt_or_io(input_values=[value3])
            value5 = m5.run_to_halt_or_io(input_values=[value4])
            if m5.is_halted():
                break
        return value5


    def test_something7(self):
        memory = [3, 26, 1001, 26, -4, 26, 3, 27, 1002, 27, 2, 27, 1, 27, 26, 27, 4, 27, 1001, 28, -1, 28, 1005, 28, 6,
                  99, 0, 0, 5]
        phases = [9, 8, 7, 6, 5]

        value5 = self.calculate_feedback(memory, phases)
        self.assertEqual(139629729, value5)

    def test_something8(self):
        memory = [3, 52, 1001, 52, -5, 52, 3, 53, 1, 52, 56, 54, 1007, 54, 5, 55, 1005, 55, 26, 1001, 54,
    -5, 54, 1105, 1, 12, 1, 53, 54, 53, 1008, 54, 0, 55, 1001, 55, 1, 55, 2, 53, 55, 53, 4,
    53, 1001, 56, -1, 56, 1005, 56, 6, 99, 0, 0, 0, 0, 10]
        phases = [9, 7, 8, 5, 6]

        value5 = self.calculate_feedback(memory, phases)
        self.assertEqual(18216, value5)

    def test_something9(self):
        memory = [3, 52, 1001, 52, -5, 52, 3, 53, 1, 52, 56, 54, 1007, 54, 5, 55, 1005, 55, 26, 1001, 54,
                  -5, 54, 1105, 1, 12, 1, 53, 54, 53, 1008, 54, 0, 55, 1001, 55, 1, 55, 2, 53, 55, 53, 4,
                  53, 1001, 56, -1, 56, 1005, 56, 6, 99, 0, 0, 0, 0, 10]

        max_gain = None
        best_phases = None
        for p in itertools.permutations([9, 8, 7, 6, 5], 5):
            phases = list(p)
            gain = self.calculate_feedback(memory, phases)
            if max_gain is None or gain > max_gain:
                max_gain = gain
                best_phases = phases
        print(max_gain, best_phases)
        self.assertEqual(18216, max_gain)
        self.assertEqual([9, 7, 8, 5, 6], best_phases)


    def test_something10(self):
        memory = [3, 26, 1001, 26, -4, 26, 3, 27, 1002, 27, 2, 27, 1, 27, 26, 27, 4, 27, 1001, 28, -1, 28, 1005, 28, 6,
                  99, 0, 0, 5]

        max_gain = None
        best_phases = None
        for p in itertools.permutations([9, 8, 7, 6, 5], 5):
            phases = list(p)
            gain = self.calculate_feedback(memory, phases)
            if max_gain is None or gain > max_gain:
                max_gain = gain
                best_phases = phases
        print(max_gain, best_phases)
        self.assertEqual(139629729, max_gain)
        self.assertEqual([9, 8, 7, 6, 5], best_phases)


    def test_part2(self):
        memory = [3,8,1001,8,10,8,105,1,0,0,21,38,59,84,97,110,191,272,353,434,99999,3,9,1002,9,2,9,101,4,9,9,1002,9,2,9,4,9,99,3,9,102,5,9,9,1001,9,3,9,1002,9,5,9,101,5,9,9,4,9,99,3,9,102,5,9,9,101,5,9,9,1002,9,3,9,101,2,9,9,1002,9,4,9,4,9,99,3,9,101,3,9,9,1002,9,3,9,4,9,99,3,9,102,5,9,9,1001,9,3,9,4,9,99,3,9,101,2,9,9,4,9,3,9,102,2,9,9,4,9,3,9,101,1,9,9,4,9,3,9,1002,9,2,9,4,9,3,9,1002,9,2,9,4,9,3,9,101,2,9,9,4,9,3,9,1001,9,2,9,4,9,3,9,102,2,9,9,4,9,3,9,101,2,9,9,4,9,3,9,1002,9,2,9,4,9,99,3,9,1002,9,2,9,4,9,3,9,1002,9,2,9,4,9,3,9,1002,9,2,9,4,9,3,9,101,1,9,9,4,9,3,9,1002,9,2,9,4,9,3,9,101,1,9,9,4,9,3,9,101,2,9,9,4,9,3,9,1001,9,1,9,4,9,3,9,1001,9,1,9,4,9,3,9,1001,9,2,9,4,9,99,3,9,1001,9,2,9,4,9,3,9,1002,9,2,9,4,9,3,9,102,2,9,9,4,9,3,9,1002,9,2,9,4,9,3,9,1001,9,2,9,4,9,3,9,1001,9,2,9,4,9,3,9,1001,9,1,9,4,9,3,9,1002,9,2,9,4,9,3,9,102,2,9,9,4,9,3,9,1002,9,2,9,4,9,99,3,9,101,2,9,9,4,9,3,9,101,1,9,9,4,9,3,9,102,2,9,9,4,9,3,9,101,1,9,9,4,9,3,9,101,2,9,9,4,9,3,9,101,1,9,9,4,9,3,9,102,2,9,9,4,9,3,9,1001,9,2,9,4,9,3,9,1002,9,2,9,4,9,3,9,1002,9,2,9,4,9,99,3,9,1001,9,1,9,4,9,3,9,102,2,9,9,4,9,3,9,102,2,9,9,4,9,3,9,1001,9,2,9,4,9,3,9,101,1,9,9,4,9,3,9,1002,9,2,9,4,9,3,9,1001,9,1,9,4,9,3,9,102,2,9,9,4,9,3,9,1001,9,2,9,4,9,3,9,101,1,9,9,4,9,99]

        max_gain = None
        best_phases = None
        for p in itertools.permutations([9, 8, 7, 6, 5], 5):
            phases = list(p)
            gain = self.calculate_feedback(memory, phases)
            if max_gain is None or gain > max_gain:
                max_gain = gain
                best_phases = phases
        print(max_gain, best_phases)
        self.assertEqual(63103596, max_gain)
        self.assertEqual([8, 5, 9, 7, 6], best_phases)



if __name__ == '__main__':
    unittest.main()
