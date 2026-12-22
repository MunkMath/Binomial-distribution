from Probabilities import *
import pandas as pd
import pygal
import math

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
chance_plain = Binom_exact(1,target_probability,1)
chance_bonus = Binom_exact(1,target_probabilityBonus,1)
chance_adv = Binom_lower(2,target_probability,1)
chance_adv_bonus = Binom_lower(2,target_probabilityBonus,1)
chance_disadv = (1 - Binom_lower(2,target_failure,1))
chance_disadv_bonus = (1 - Binom_lower(2,target_failureBonus,1))


#Lists
Distribution = {
"Bonus dice is a 1d" + str(bonus) : ["Normal roll", "Advantage", "Disadvantage"],
 "Without bonus dice" : [chance_plain, chance_adv, chance_disadv],
 "Average with bonus dice" : [chance_bonus, chance_adv_bonus, chance_disadv_bonus],
}

frame = pd.DataFrame(Distribution)
show = frame.to_markdown(index=False, tablefmt = "grid", colalign = ("center", "center", "center"))
print(show)
