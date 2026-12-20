
from Combinatorics import *
import numpy as np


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





def Binom_upper(N,p,s):

    """
    Computes the probability of having at most s-many successes at probability s
    """

    probs = list(Binom_exact(N,p,k) for k in range(s))
    return sum(probs)
    




def Binom_lower(N,p,s):

    """
    Computes the probability of having at least s-many successes at probability s
    """

    return 1-Binom_upper(N,p,s)




def Binom_mean(N,p,s):

    """
    Computes the mean.
    """

    return N*p 




def Binom_dev(N,p,s):

    """
    Computes the standard deviation
    """

    return np.sqrt(N*p*(1-p))