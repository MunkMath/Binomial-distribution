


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



