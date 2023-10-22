import unittest
import day02

class MyTestCase(unittest.TestCase):

    def test_something1(self):
        memory = [1, 9, 10, 3, 2, 3, 11, 0, 99, 30, 40, 50]
        rc = day02.run_program(memory)
        self.assertEqual(rc, 3500)

    def test_something2(self):
        memory = [1, 0, 0, 0, 99]
        rc = day02.run_program(memory)
        self.assertEqual(rc, 2)

    def test_something3(self):
        memory = [2,3,0,3,99]
        rc = day02.run_program(memory,3)
        self.assertEqual(rc, 6)

    def test_something4(self):
        memory = [2,4,4,5,99,0]
        rc = day02.run_program(memory,5)
        self.assertEqual(rc, 9801)

    def test_something5(self):
        memory = [1,1,1,4,99,5,6,0,99]
        rc = day02.run_program(memory)
        self.assertEqual(rc, 30)

    def testListCopy(self):
        memory = [1,2,3]
        memory2 = list(memory)
        memory2[0] = 999
        self.assertEqual(memory[0], 1)
        self.assertEqual(memory2[0], 999)

if __name__ == '__main__':
    unittest.main()
