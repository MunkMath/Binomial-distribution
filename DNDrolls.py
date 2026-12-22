from Probabilities import *
import pandas as pd
import pygal
import math
from great_tables import GT

"""
This program yields a table of chances for a success in a 1d20 roll, accounting for modifiers, bonuses and (dis)advantages.
"""

#Inputs for target roll, modifiers and bonuses
target = int(input("Enter target roll: "))
mod = int(input("Enter any modifier bonus (e.g. from proficiency) as an integer: "))
bonus = int(input("Enter any additional dice bonus as N, N representing 1dN. Enter 0 if no bonus applies: "))
bonus_avg = math.floor((bonus + 1)/2)

#Probabilities from 1dN dice roll inputs turned into probabilities
target_probability = len(list(range(target - mod,21)))/20
target_probabilityBonus = len(list(range(target - (bonus_avg + mod),21)))/20
target_failure = (1 - target_probability)
target_failureBonus = (1 - target_probabilityBonus)

#Binomial calculuations for advantages and disadvantages
#The %.2f" % is a classical rounding to two decimals code in Python lingo
chance_plain = "%.2f" % Binom_exact(1,target_probability,1)
chance_bonus = "%.2f" % Binom_exact(1,target_probabilityBonus,1)
chance_adv = "%.2f" % Binom_lower(2,target_probability,1)
chance_adv_bonus = "%.2f" % Binom_lower(2,target_probabilityBonus,1)
chance_disadv = "%.2f" % (1 - Binom_lower(2,target_failure,1))
chance_disadv_bonus = "%.2f" % (1 - Binom_lower(2,target_failureBonus,1))

non_bonus = []

#Lists
Distribution = {
"Bonus dice is a 1d" + str(bonus) : ["Normal roll", "Advantage", "Disadvantage"],
"Without bonus dice" : [chance_plain, chance_adv, chance_disadv],
"Average with bonus dice" : [chance_bonus, chance_adv_bonus, chance_disadv_bonus],
}

frame = pd.DataFrame(Distribution)



"""
#These lines are lowkey Pandas dataframe shower with markdown
show = frame.to_markdown(index=False, tablefmt = "grid", colalign = ("center", "center", "center"))
print(show)
"""



#Uses great_tables.
#Things to note: DataFrames always store the dictionary columns names as their key-names, NOT values
#cols_align and cols_width do what you expect. px is pixels unit

table = (
GT(frame)
.tab_header("Overview of chances")
.fmt_percent(columns = ["Without bonus dice", "Average with bonus dice"], decimals=0)
.cols_align(align="center", columns = ["Without bonus dice", "Average with bonus dice"])
.cols_width({
"Without bonus dice" : "140px",
"Average with bonus dice" : "140px",
})
)


table.gtsave("Overview.png")