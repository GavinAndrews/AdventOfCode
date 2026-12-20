import unittest
import day05

class MyTestCase(unittest.TestCase):

    def test_something1(self):
        memory = [1, 9, 10, 3, 2, 3, 11, 0, 99, 30, 40, 50]
        rc = day05.run_program(memory)
        self.assertEqual(rc, 3500)

    def test_something2(self):
        memory = [1, 0, 0, 0, 99]
        rc = day05.run_program(memory)
        self.assertEqual(rc, 2)

    def test_something3(self):
        memory = [2,3,0,3,99]
        rc = day05.run_program(memory,3)
        self.assertEqual(rc, 6)

    def test_something4(self):
        memory = [2,4,4,5,99,0]
        rc = day05.run_program(memory,5)
        self.assertEqual(rc, 9801)

    def test_something5(self):
        memory = [1,1,1,4,99,5,6,0,99]
        rc = day05.run_program(memory)
        self.assertEqual(rc, 30)

    def testListCopy(self):
        memory = [1,2,3]
        memory2 = list(memory)
        memory2[0] = 999
        self.assertEqual(memory[0], 1)
        self.assertEqual(memory2[0], 999)

    def test_something6(self):
        memory = [1002,4,3,4,33]
        rc = day05.run_program(memory)
        self.assertEqual(rc, 1002)


    def test_part2_p1(self):
        memory = [3, 9, 8, 9, 10, 9, 4, 9, 99, -1, 8]
        rc = day05.run_program(memory, input_value=8, return_memory=False)
        self.assertEqual(rc, 1)
        memory = [3, 9, 8, 9, 10, 9, 4, 9, 99, -1, 8]
        rc = day05.run_program(memory, input_value=12, return_memory=False)
        self.assertEqual(rc, 0)


    def test_part2_p2(self):
        memory = [3,9,7,9,10,9,4,9,99,-1,8]
        rc = day05.run_program(memory, input_value=7, return_memory=False)
        self.assertEqual(rc, 1)
        memory = [3,9,7,9,10,9,4,9,99,-1,8]
        rc = day05.run_program(memory, input_value=12, return_memory=False)
        self.assertEqual(rc, 0)


    def test_part2_p3(self):
        memory = [3,3,1108,-1,8,3,4,3,99]
        rc = day05.run_program(memory, input_value=8, return_memory=False)
        self.assertEqual(rc, 1)
        memory = [3,3,1108,-1,8,3,4,3,99]
        rc = day05.run_program(memory, input_value=12, return_memory=False)
        self.assertEqual(rc, 0)


    def test_part2_p4(self):
        memory = [3,3,1107,-1,8,3,4,3,99]
        rc = day05.run_program(memory, input_value=7, return_memory=False)
        self.assertEqual(rc, 1)
        memory = [3,3,1107,-1,8,3,4,3,99]
        rc = day05.run_program(memory, input_value=12, return_memory=False)
        self.assertEqual(rc, 0)


    def test_XXXpart2_jp1(self):
        memory = [3, 12, 6, 12, 15, 1, 13, 14, 13, 4, 13, 99, -1, 0, 1, 9]
        rc = day05.run_program(memory, input_value=0, return_memory=False)
        self.assertEqual(rc, 0)
        memory = [3, 12, 6, 12, 15, 1, 13, 14, 13, 4, 13, 99, -1, 0, 1, 9]
        rc = day05.run_program(memory, input_value=123, return_memory=False)
        self.assertEqual(rc, 1)


    def test_XXXpart2_jp2(self):
        memory = [3,3,1105,-1,9,1101,0,0,12,4,12,99,1]
        rc = day05.run_program(memory, input_value=0, return_memory=False)
        self.assertEqual(rc, 0)
        memory = [3,3,1105,-1,9,1101,0,0,12,4,12,99,1]
        rc = day05.run_program(memory, input_value=123, return_memory=False)
        self.assertEqual(rc, 1)


    def test_XXXpart2_jp3(self):
        memory = [3,21,1008,21,8,20,1005,20,22,107,8,21,20,1006,20,31,
                    1106,0,36,98,0,0,1002,21,125,20,4,20,1105,1,46,104,
                            999,1105,1,46,1101,1000,1,20,4,20,1105,1,46,98,99]
        rc = day05.run_program(memory, input_value=7, return_memory=False)
        self.assertEqual(rc, 999)
        memory = [3,21,1008,21,8,20,1005,20,22,107,8,21,20,1006,20,31,1106,0,36,98,0,0,1002,21,125,20,4,20,1105,1,46,104,999,1105,1,46,1101,1000,1,20,4,20,1105,1,46,98,99]
        rc = day05.run_program(memory, input_value=8, return_memory=False)
        self.assertEqual(rc, 1000)
        memory = [3,21,1008,21,8,20,1005,20,22,107,8,21,20,1006,20,31,1106,0,36,98,0,0,1002,21,125,20,4,20,1105,1,46,104,999,1105,1,46,1101,1000,1,20,4,20,1105,1,46,98,99]
        rc = day05.run_program(memory, input_value=9, return_memory=False)
        self.assertEqual(rc, 1001)










if __name__ == '__main__':
    unittest.main()
