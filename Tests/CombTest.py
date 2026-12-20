from Combinatorics import *
import unittest



class Test(unittest.TestCase):

    """
    Small unittest for binomial coefficient
    """

    def setUp(self):
        self.case_one = [7,3]
        self.case_two = [6,2]

    def test_choose(self):
        output_one = Choose(*self.case_one)
        output_two = Choose(*self.case_two)
        self.assertEqual(output_one,35)
        self.assertEqual(output_two,15)
unittest.main()