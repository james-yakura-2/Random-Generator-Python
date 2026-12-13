import os
import sys
path=os.path.dirname(__file__)
root=os.path.join(path, "..")
sys.path.append(root)

from Generators.Generator import Generator

class Die(Generator):
    def __init__(self, randomizer, sides):
        super().__init__(randomizer)
        self.sides = sides

    def Summarize(self, verboseInput):
        return verboseInput;

    def Generate(self):
        return self.sides[self.randomizer.Next(0, len(self.sides) - 1)]