from Probabilities import *
import pandas

Trials = int(input("Enter number of trials: "))
Prob = float(input("Enter probability for succes in decimal form: "))
Suc = int(input("Enter the number of succes as a positive integer: "))

exact = Binom_exact(Trials,Prob,Suc)
least = Binom_lower(Trials,Prob,Suc)
most = Binom_upper(Trials,Prob,Suc)

Distribution = {
"Trials:" : Trials, 
"Probability of success:" : Prob,
"Number of successes:" : Suc,
"Probability of exactly n successes:" : exact,
"Probability of at least n succses:" : least,
"Probability of at most n succeses:" : most,
}

frame = pd.Dataframe(Distribution)
print(frame)