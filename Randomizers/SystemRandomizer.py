import random

import os
import sys
path=os.path.dirname(__file__)
root=os.path.join(path, "..")
sys.path.append(root)

from Randomizers.Randomizer import Randomizer

#A Randomizer that uses the built-in random module to generate random numbers.
class SystemRandomizer(Randomizer):


    def __init__(self):
        super().__init__()

    def Next(self, min: int, max: int):
        return random.randint(min, max)