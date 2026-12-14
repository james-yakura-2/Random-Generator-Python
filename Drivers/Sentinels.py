
from utils import getInt, getYesNo

import os
import sys
path=os.path.dirname(__file__)
root=os.path.join(path, "..")
sys.path.append(root)

from Randomizers.SystemRandomizer import SystemRandomizer
from Generators.Die import Die
from Generators.Processors.Summary.Sum import Sum
from Generators.Processors.Lock import Lock
from Generators.Processors.Summary.Least import Least
from Generators.Processors.Summary.Median import Median
from Generators.Processors.Summary.Greatest import Greatest

running=True
while running:
    die1=Die(SystemRandomizer(), list(range(1, getInt("How many sides for die 1? ") + 1)))
    die2=Die(SystemRandomizer(), list(range(1, getInt("How many sides for die 2? ") + 1)))
    die3=Die(SystemRandomizer(), list(range(1, getInt("How many sides for die 3? ") + 1)))

    dice=(die1, die2, die3)

    roll=Lock(SystemRandomizer(), dice)
    print(roll.Verbose())
    print("Max:", Greatest(SystemRandomizer(), (roll,)).Terse())
    print("Mid:", Median(SystemRandomizer(), (roll,)).Terse())
    print("Min:", Least(SystemRandomizer(), (roll,)).Terse())


    if not getYesNo("Roll again? (y/n)"):
        running=False

print("Bye!")