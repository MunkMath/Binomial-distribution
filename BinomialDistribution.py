from Probabilities import *
import pandas as pd

"""
This program computes all relevant information for the binomial distribution and yields values as a table.
"""


Trials = int(input("Enter number of trials: "))
Prob = float(input("Enter probability for succes in decimal form: "))
Suc = int(input("Enter the number of succes as a positive integer: "))

exact = Binom_exact(Trials,Prob,Suc)
least = Binom_lower(Trials,Prob,Suc)
most = Binom_upper(Trials,Prob,Suc)
mean = Binom_mean(Trials,Prob,Suc)
dev = Binom_dev(Trials,Prob,Suc)

Distribution = {
"Information" : ["Number of trials:", "Probability of success:", "Number of successes:", "Exactly n successes:", "At least n succses:", "At most n succeses:", "Mean:", "Standard deviation:"],
 "Outputs" : [Trials, Prob, Suc, exact, least, most, mean, dev],
}

frame = pd.DataFrame(Distribution)
print(frame.to_markdown(index=False, tablefmt="grid", colalign=("center", "center", "center")))