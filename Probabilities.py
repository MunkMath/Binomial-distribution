
from Combinatorics import *


def Binom_exact(N,p,s):

    """
    Computes the probability of having exactly s-many successes at probability s
    """

    if N <= 0 or not isinstance(N,int):
        print("N not a positive integer")
        return None

    if N<s:
        print("Number of successes cannot exceed number of repeats")
        return None

    if not 0<=p<=1:
        print("Enter a probability between 0 and 1")


    f = N - s
    return Choose(N,s) * p**(s) * (1-p)**(f)


print(Binom_exact(6,0.5,2))