from utils import getInt, getYesNo
from Randomizer.SystemRandomizer import SystemRandomizer
from Generators.Dice.Die import Die
from Generators.Processors.Summary.Sum import Sum

running=True
while running:
    sides=getInt("How many sides? ")
    numDice=getInt("How many dice? ")

    dice=()
    for i in range(numDice):
        die=Die(SystemRandomizer(), list(range(1, sides + 1)))
        dice+=(die,)

    roll=Sum(SystemRandomizer(), dice)
    print(roll.Verbose())


    if not getYesNo("Roll again? (y/n)"):
        running=False