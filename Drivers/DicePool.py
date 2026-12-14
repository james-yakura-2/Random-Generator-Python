from utils import getInt, getYesNo

import os
import sys
path=os.path.dirname(__file__)
root=os.path.join(path, "..")
sys.path.append(root)

from Randomizers.SystemRandomizer import SystemRandomizer
from Generators.Processors.Summary.Count import Count
from Generators.Die import Die
from Generators.Processors.Summary.Sum import Sum
from Generators.Processors.Filter.GreaterThan import GreaterThan
from Generators.Processors.GeneratorModifiers.ExplodeIfGreaterThan import ExplodeIfGreaterThan

running=True
while running:
    sides=getInt("How many sides? ")
    numDice=getInt("How many dice? ")
    target=getInt("What is the target number? ")
    explode=getInt("What is the threshold for exploding dice? (exceed sides for no exploding) ")

    dice=()
    for i in range(numDice):
        die=Die(SystemRandomizer(), list(range(1, sides + 1)))
        dice+=(die,)

    roll=Count(SystemRandomizer(), (GreaterThan(SystemRandomizer(), (ExplodeIfGreaterThan(SystemRandomizer(), dice, explode-1),), target-1),))
    print(roll.Verbose())


    if not getYesNo("Roll again? (y/n)"):
        running=False

print("Bye!")