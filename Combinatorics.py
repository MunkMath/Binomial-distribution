
import unittest


def Fac(N):

    "Computes factorial of a nonnegative integer with a memo for speed"

    computed = {0:1}

    if N in computed:
        return computed[N]

    Product = Fac(N-1)*N
    computed[N] = Product
    return Product





def Choose(N,K):

    "Computes combinations for K choices of N possibles: Binomial coefficient"

    diff = N - K
    return Fac(N)/(Fac(K) * Fac(diff))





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