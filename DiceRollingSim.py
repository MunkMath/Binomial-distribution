from random import randint
from DiceClass import Dice
import pandas as pd
import pygal


target_roll = int(input("Enter roll needing for DC save: "))
die_one = Dice(20)
die_two = Dice(4)

#Lines to list 100 random rolls of two 20-sided die
#Inspired by rolling with an extra 1d4 from Bless or otherwise in dnd 5e
rolls = []
for roll_number in range(100):
    result = die_one.roll() + die_two.roll()
    rolls.append(result)


#Success list
win_list = []
for value in rolls:
    if value >= target_roll:
        win_list.append(value)



#List of simulating frequencies
frequencies = []
for face in range(2, die_one.num_sides + 5):
    freq = rolls.count(face)
    frequencies.append(freq)

win_count = len(win_list)
frequencies.append(win_count)


#Probabilities
probs = []
for entry in frequencies:
    p = entry/100
    probs.append(p)


Range_list = list(range(2,25))
Range_list.append(str(target_roll) + " or above")

#Table creation
Table = {
"Values" : Range_list,
"Frequency": frequencies,
"Probabiltiies": probs,
}

frame = pd.DataFrame(Table)
print(frame.to_markdown(index=False, tablefmt="grid", colalign=("center", "center", "center")))


hist = pygal.Bar(range = (0,1))
hist.title = "Simualtion of 100 rolls a d20 and a d6. Save DC is " + str(target_roll)
hist.xtitle = "Total roll"
hist.ytitle = "Frequencies in probabilities"
hist.x_labels = list(range(2,25))

hist.add("D20 and D4", probs)
hist.render_to_file("save_visual.svg")