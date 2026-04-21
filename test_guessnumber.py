from main import guess_number, findNumberBetween
import unittest

class TestSumOfTwo(unittest.TestCase):

    def test_findNumberBetween_1(self):
        self.assertEqual(findNumberBetween(10, 0, 20), [10, 1])

    def test_findNumberBetween_error(self):
        self.assertEqual(findNumberBetween(20, 0, 10), [])

    def test_guess_number_1(self):
        self.assertEqual(guess_number(5, [0,2,3,5,8]), [5,2])

    def test_guess_number_error(self):
        self.assertEqual(guess_number(20, [0,10]), [])

if __name__ == '__main__':
    unittest.main()
